#!/usr/bin/env python3
"""Pre-flight verification gate for the built Jekyll site in _site/."""

from __future__ import annotations

import argparse
import hashlib
import html as html_lib
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

ALLOWED_EMAIL = "william.kirschenman@nps.edu"
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

PII_PATTERNS = [
    ("phone_910", re.compile(r"910[- .\u00b7]*527|527[- .\u00b7]*5377")),
    ("monterey_street", re.compile(r"5249\s+Revere", re.I)),
    ("cary_street", re.compile(r"115\s+Hilda", re.I)),
    ("ncsu_email", re.compile(r"wkkirsch@ncsu\.edu", re.I)),
    ("office_room", re.compile(r"Glasgow\s*236", re.I)),
]

BANNED_ASSETS = [
    "mdbootstrap",
    "bootstrap.min",
    "jquery",
    "altmetric",
    "dimensions.ai",
    "Material+Icons",
    "ninja-keys",
]

VOICE_CHECKS = [
    ("em_dash", re.compile(r"\u2014|&mdash;|&#8212;")),
    ("curly_quote", re.compile(r"[\u2018\u2019\u201c\u201d]")),
    ("not_just_foil", re.compile(r"\bnot\s+just\b", re.I)),
    (
        "ai_buzzword",
        re.compile(
            r"\b(delve|tapestry|underscore[sd]?|pivotal|showcase[sd]?|leverage[sd]?|facilitate[sd]?|harnesses)\b",
            re.I,
        ),
    ),
]


def check_pii_and_emails(
    text: str,
    source_label: str,
    errors: list[str],
    *,
    enforce_email_allowlist: bool = True,
) -> None:
    """Scan text for disallowed personal info and non-NPS email addresses."""
    for label, pat in PII_PATTERNS:
        if pat.search(text):
            errors.append(f"PII match ({label}) in {source_label}")
    if enforce_email_allowlist:
        for match in EMAIL_RE.findall(text):
            if match.lower() != ALLOWED_EMAIL:
                errors.append(f"Disallowed email '{match}' in {source_label}")


def strip_non_authored_sections(raw_html: str) -> str:
    txt = re.sub(r"<head\b.*?</head>", " ", raw_html, flags=re.S | re.I)
    txt = re.sub(r"<script\b.*?</script>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<style\b.*?</style>", " ", txt, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    return html_lib.unescape(txt)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify built Jekyll site output.")
    parser.add_argument("site_dir", nargs="?", default="_site", help="Path to built site directory")
    parser.add_argument(
        "--require-pdftotext",
        action="store_true",
        help="Fail if pdftotext is unavailable for scanning all public PDFs.",
    )
    args = parser.parse_args()

    site_dir = Path(args.site_dir).resolve()
    repo_root = Path.cwd().resolve()
    errors: list[str] = []

    if not site_dir.is_dir():
        print(f"ERROR: Built site directory not found: {site_dir}", file=sys.stderr)
        return 1

    # 1. Confirm deprecated PII artifacts are absent and dual CV PDFs match
    for forbidden in ["assets/json/resume.json", "files/Kirschenman_CV_22APR25.pdf"]:
        if (site_dir / forbidden).exists():
            errors.append(f"Forbidden stale PII file still present in _site/: {forbidden}")

    cv_assets = site_dir / "assets/pdf/Kirschenman_CV.pdf"
    cv_files = site_dir / "files/Kirschenman_CV.pdf"
    if not cv_assets.exists() or not cv_files.exists():
        errors.append("Missing public CV PDF in assets/pdf/ or files/")
    else:
        h1 = hashlib.sha256(cv_assets.read_bytes()).hexdigest()
        h2 = hashlib.sha256(cv_files.read_bytes()).hexdigest()
        if h1 != h2:
            errors.append("CV PDF mismatch between assets/pdf/Kirschenman_CV.pdf and files/Kirschenman_CV.pdf")

    # The legacy files still have public URLs even when no page links to them.
    pdfs = sorted(site_dir.rglob("*.pdf"))
    if shutil.which("pdftotext"):
        for pdf in pdfs:
            label = pdf.relative_to(site_dir).as_posix()
            pdf_txt = subprocess.check_output(["pdftotext", str(pdf), "-"], text=True)
            check_pii_and_emails(pdf_txt, label, errors)
            if re.search(r"(?<!\d)\(?\d{3}\)?[. -]\d{3}[-.]\d{4}(?!\d)", pdf_txt):
                errors.append(f"Possible phone number in {label}")
            if pdf == cv_assets and re.search(r"[\u2018\u201c\u201d]", pdf_txt):
                errors.append("Curly quotation marks found in public CV PDF")
            if shutil.which("pdfinfo"):
                urls = subprocess.check_output(["pdfinfo", "-url", str(pdf)], text=True)
                check_pii_and_emails(unquote(urls), label + " links", errors)
                if "willk30.github.io/documents/" in unquote(urls):
                    errors.append(f"Link to the separate /documents/ site in {label}. Use /files/ instead.")
    elif args.require_pdftotext:
        errors.append("pdftotext is required to verify PDF contact information")
    else:
        print("WARNING: PDF checks skipped (pdftotext unavailable).", file=sys.stderr)

    # 2. Scan all built text files and PowerPoint decks for PII and non-NPS emails
    pptx_count = 0
    for path in site_dir.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(site_dir).as_posix()
        suffix = path.suffix.lower()
        if suffix == ".pptx":
            pptx_count += 1
            try:
                with zipfile.ZipFile(path) as zf:
                    bad = zf.testzip()
                    if bad is not None:
                        errors.append(f"Corrupt zip entry '{bad}' in {rel}")
                    for name in zf.namelist():
                        if name.endswith((".xml", ".rels")):
                            member_txt = html_lib.unescape(zf.read(name).decode("utf-8", errors="replace"))
                            check_pii_and_emails(member_txt, f"{rel}:{name}", errors)
            except zipfile.BadZipFile:
                errors.append(f"Invalid PowerPoint zip archive: {rel}")
            continue

        if suffix not in {".html", ".xml", ".json", ".txt"}:
            continue
        raw_content = path.read_text(encoding="utf-8", errors="replace")
        scan_content = html_lib.unescape(raw_content) if suffix in {".html", ".xml"} else raw_content
        check_pii_and_emails(
            scan_content,
            rel,
            errors,
            enforce_email_allowlist=not rel.startswith("materials/"),
        )

    # 3. Check HTML hygiene, internal links, H1 counts, canonical links, voice rules
    html_files = sorted(site_dir.rglob("*.html"))
    if not html_files:
        errors.append("No HTML files built in _site/")

    required_routes = [
        "index.html",
        "research/index.html",
        "publications/index.html",
        "teaching/index.html",
        "writing/index.html",
        "talks/index.html",
        "cv/index.html",
        "news/index.html",
        "404.html",
        "materials/agentic-ai-primer.html",
        "materials/beyond-stochastic-parrots.html",
    ]
    for route in required_routes:
        if not (site_dir / route).is_file():
            errors.append(f"Missing required route in _site/: {route}")

    fragment_ids = {
        path: set(re.findall(r'\bid=["\']([^"\']+)', path.read_text(encoding="utf-8")))
        for path in html_files
    }
    for html_path in html_files:
        rel = html_path.relative_to(site_dir).as_posix()
        raw = html_path.read_text(encoding="utf-8", errors="replace")
        is_standalone_material = rel.startswith("materials/")

        if re.search(r'<script[^>]*\bsrc=["\']\s*["\']', raw, flags=re.I):
            errors.append(f"Empty <script src=''> tag in {rel}")

        if not is_standalone_material:
            for dep in BANNED_ASSETS:
                if dep in raw:
                    errors.append(f"Banned legacy asset reference '{dep}' in {rel}")

            if '<link rel="canonical"' not in raw:
                errors.append(f"Missing canonical link in {rel}")

            h1_count = len(re.findall(r"<h1\b", raw, flags=re.I))
            if h1_count != 1:
                errors.append(f"Expected 1 <h1> in {rel}, found {h1_count}")

            substack_links = re.findall(r'href="https://willk30\.substack\.com[^"]*"', raw)
            if len(substack_links) != int(rel == "writing/index.html"):
                errors.append(f"Expected only one Substack link on Writing and none elsewhere: {rel}")
            if re.search(r'href="https://doi.org/10\.31224/', raw):
                errors.append(f"Preprint link for a published article in {rel}")
            authored = strip_non_authored_sections(raw)
            for label, pat in VOICE_CHECKS:
                m = pat.search(authored)
                if m:
                    errors.append(f"Voice check '{label}' triggered in {rel}: {m.group(0)!r}")

        for attr_val in re.findall(r'(?:href|src)=["\']([^"\']+)["\']', raw, flags=re.I):
            url = urlsplit(html_lib.unescape(attr_val))
            if url.hostname in (None, "willk30.github.io") and unquote(url.path).startswith("/documents/"):
                errors.append(f"Link to the separate /documents/ site in {rel}. Use /files/ instead.")
            if url.scheme or url.netloc:
                continue
            if url.path and not url.path.startswith("/"):
                continue
            target = site_dir / unquote(url.path).lstrip("/") if url.path else html_path
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.append(f"Broken internal link '{attr_val}' in {rel}")
            elif url.fragment and target in fragment_ids and not is_standalone_material:
                if unquote(url.fragment) not in fragment_ids[target]:
                    errors.append(f"Missing anchor '{attr_val}' in {rel}")

    # 4. Payload & theme file budget
    theme_files = []
    for sub in ["_layouts", "_includes", "assets/css", "assets/js"]:
        p = repo_root / sub
        if p.exists():
            theme_files.extend([f for f in p.rglob("*") if f.is_file()])
    theme_bytes = sum(f.stat().st_size for f in theme_files)

    css_path = site_dir / "assets/css/main.css"
    css_bytes = css_path.stat().st_size if css_path.exists() else 0
    if css_bytes == 0:
        errors.append("Missing compiled _site/assets/css/main.css")
    elif css_bytes > 24 * 1024:
        errors.append(f"CSS bundle exceeds 24 KB limit: {css_bytes} bytes")

    js_files = list((site_dir / "assets/js").glob("*.js")) if (site_dir / "assets/js").is_dir() else []
    js_bytes = sum(f.stat().st_size for f in js_files)
    if js_bytes > 12 * 1024:
        errors.append(f"JS payload exceeds 12 KB limit: {js_bytes} bytes")

    webp_path = site_dir / "assets/img/prof_pic.webp"
    webp_bytes = webp_path.stat().st_size if webp_path.exists() else 0

    print("=== SITE VERIFICATION SUMMARY ===")
    print(f"HTML routes checked: {len(html_files)} (+ {pptx_count} PPTX decks scanned)")
    print(f"PDF files checked:    {len(pdfs) if shutil.which('pdftotext') else 0}")
    print(f"Theme plumbing files: {len(theme_files)} files ({theme_bytes / 1024:.1f} KB source)")
    print(f"Compiled main.css:    {css_bytes:,} bytes ({css_bytes / 1024:.2f} KB)")
    print(f"Total custom JS:      {js_bytes:,} bytes ({js_bytes / 1024:.2f} KB across {len(js_files)} files)")
    print(f"Avatar (WebP):        {webp_bytes:,} bytes ({webp_bytes / 1024:.2f} KB)")

    if errors:
        print("\nFAILURES:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("\nAll configured checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
