#!/usr/bin/env python3
"""Sync Field Essays and Field Dispatches from Substack into _data/writing.yml.

Uses Python 3 standard library only. Preserves the existing `media:` section
verbatim, preserves `essays:` by canonical URL, and keeps existing `dispatches:`
when a fetch returns zero usable dispatches.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ARCHIVE_URL = "https://willk30.substack.com/api/v1/archive"
MAX_DISPATCHES = 6
MAX_PAGES = 6


def is_valid_https_url(url: str) -> bool:
    if not url or any(ch.isspace() or ord(ch) < 32 for ch in url):
        return False
    try:
        parsed = urllib.parse.urlparse(url)
        _ = parsed.port
    except ValueError:
        return False
    host = parsed.hostname or ""
    return (
        parsed.scheme == "https"
        and bool(host)
        and "." in host
        and not host.startswith(".")
        and not host.endswith(".")
    )


def normalize_url(url: str) -> str:
    cleaned = (url or "").strip().rstrip("/")
    return cleaned if is_valid_https_url(cleaned) else ""


def clean_text(text: str) -> str:
    s = re.sub(r"\s+", " ", (text or "")).strip()
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace(" \u2014 ", ", ").replace("\u2014", ", ")
    s = s.replace(" \u2013 ", " - ").replace("\u2013", "-")
    return s


def clean_subtitle(text: str, max_len: int = 160) -> str:
    s = clean_text(text)
    if len(s) > max_len:
        cut = s[: max_len - 3].rsplit(" ", 1)[0]
        s = cut.rstrip(",;:") + "..."
    return s


def unquote_yaml(val: str) -> str:
    v = val.strip()
    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
        inner = v[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    if len(v) >= 2 and v[0] == "'" and v[-1] == "'":
        return v[1:-1].replace("''", "'")
    return v


def parse_existing_writing(text: str) -> tuple[list[dict], list[dict], str]:
    """Extract existing essays, dispatches, and the exact trailing media block."""
    m_media = re.search(r"(?m)^media:\s*$", text)
    if m_media:
        head = text[: m_media.start()]
        media_block = text[m_media.start() :].rstrip() + "\n"
    else:
        head = text
        media_block = "media: []\n"

    sections: dict[str, list[dict]] = {"essays": [], "dispatches": []}
    current_sec: str | None = None
    current_item: dict | None = None

    for raw in head.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^(essays|dispatches):\s*$", line):
            if current_item and current_sec:
                sections[current_sec].append(current_item)
                current_item = None
            current_sec = line.split(":", 1)[0]
            continue
        if current_sec is None:
            continue
        m_first = re.match(r"^\s*-\s+([a-zA-Z0-9_]+):\s*(.*)$", line)
        if m_first:
            if current_item:
                sections[current_sec].append(current_item)
            current_item = {m_first.group(1): unquote_yaml(m_first.group(2))}
            continue
        m_prop = re.match(r"^\s+([a-zA-Z0-9_]+):\s*(.*)$", line)
        if m_prop and current_item is not None:
            current_item[m_prop.group(1)] = unquote_yaml(m_prop.group(2))

    if current_item and current_sec:
        sections[current_sec].append(current_item)

    return sections["essays"], sections["dispatches"], media_block


def fetch_substack_posts() -> list[dict]:
    posts: list[dict] = []
    cursor: str | None = None
    for _ in range(MAX_PAGES):
        params = {"sort": "new", "limit": "12"}
        if cursor:
            params["cursor"] = cursor
        url = f"{ARCHIVE_URL}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "willk30-site-sync/1.0 (+https://willk30.github.io)"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        batch = payload.get("posts", []) if isinstance(payload, dict) else payload
        if not batch:
            break
        posts.extend(batch)
        cursor = payload.get("nextCursor") if isinstance(payload, dict) else None
        if not cursor:
            break
    return posts


def yaml_quote(val: str) -> str:
    escaped = val.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def format_items(key: str, items: list[dict]) -> str:
    lines = [f"{key}:"]
    for item in items:
        lines.append(f"  - title: {yaml_quote(item['title'])}")
        lines.append(f"    date: {item['date']}")
        lines.append(f"    url: {yaml_quote(item['url'])}")
        if item.get("subtitle"):
            lines.append(f"    subtitle: {yaml_quote(item['subtitle'])}")
    return "\n".join(lines) + "\n"


def normalize_stored_items(items: list[dict]) -> list[dict]:
    cleaned: list[dict] = []
    for item in items:
        u = normalize_url(item.get("url", ""))
        title = clean_text(item.get("title", ""))
        date = str(item.get("date", ""))[:10]
        if not u or not title or not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
            continue
        entry = {"title": title, "date": date, "url": u}
        sub = clean_subtitle(item.get("subtitle", ""))
        if sub:
            entry["subtitle"] = sub
        cleaned.append(entry)
    return cleaned


def sync_file(writing_path: Path) -> tuple[int, int]:
    existing_text = writing_path.read_text(encoding="utf-8")
    old_essays, old_dispatches, media_block = parse_existing_writing(existing_text)

    posts = fetch_substack_posts()

    essays_by_url: dict[str, dict] = {
        e["url"]: e for e in normalize_stored_items(old_essays)
    }

    dispatches: list[dict] = []
    seen_dispatch_urls: set[str] = set()

    for p in posts:
        if not isinstance(p, dict):
            continue
        sec = p.get("section_slug", "")
        raw_url = str(p.get("canonical_url") or "")
        url = normalize_url(raw_url)
        if not url and not raw_url:
            slug = str(p.get("slug") or "").strip()
            if slug and re.match(r"^[A-Za-z0-9-]+$", slug):
                url = normalize_url(f"https://willk30.substack.com/p/{slug}")
        date = str(p.get("post_date", ""))[:10]
        title = clean_text(str(p.get("title") or ""))
        if not url or not title or not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
            continue
        subtitle = clean_subtitle(str(p.get("subtitle") or p.get("description") or ""))

        entry = {"title": title, "date": date, "url": url}
        if subtitle:
            entry["subtitle"] = subtitle

        if sec == "field-essays":
            essays_by_url[url] = entry
        elif sec == "field-dispatches" and url not in seen_dispatch_urls:
            seen_dispatch_urls.add(url)
            dispatches.append(entry)

    essays = sorted(essays_by_url.values(), key=lambda x: x["date"], reverse=True)
    if dispatches:
        dispatches = sorted(dispatches, key=lambda x: x["date"], reverse=True)[:MAX_DISPATCHES]
    else:
        dispatches = sorted(
            normalize_stored_items(old_dispatches),
            key=lambda x: x["date"],
            reverse=True,
        )[:MAX_DISPATCHES]

    new_text = (
        format_items("essays", essays)
        + "\n"
        + format_items("dispatches", dispatches)
        + "\n"
        + media_block
    )
    writing_path.write_text(new_text, encoding="utf-8")
    return len(essays), len(dispatches)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Substack posts into _data/writing.yml.")
    parser.add_argument(
        "--writing-file",
        default="_data/writing.yml",
        help="Path to _data/writing.yml",
    )
    parser.add_argument(
        "--non-fatal",
        action="store_true",
        help="Warn and keep existing file on network errors.",
    )
    args = parser.parse_args()
    writing_path = Path(args.writing_file)

    try:
        n_essays, n_dispatches = sync_file(writing_path)
        print(f"Synced _data/writing.yml: {n_essays} essays, {n_dispatches} dispatches.")
        return 0
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError, ValueError) as exc:
        msg = f"Substack sync skipped ({exc}); using committed _data/writing.yml."
        if args.non_fatal:
            print(f"WARNING: {msg}", file=sys.stderr)
            return 0
        print(f"ERROR: {msg}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
