# CLAUDE.md

Guidance for coding agents working in this repository.

## What this is

Will Kirschenman's personal academic site: a lightweight custom Jekyll site using `STIX Two Text`, `Libre Franklin`, and `jekyll-scholar`. Deployed to GitHub Pages by `.github/workflows/deploy.yml` on pushes to `master`, manual runs, and a daily Substack-sync schedule.

Will is an Assistant Professor of Operations Research at the Naval Postgraduate School (Ph.D., NC State, 2026). Public pages list his NPS email only. Never publish phone numbers, street addresses, office room numbers, or non-NPS emails.

## Where content lives

- `_pages/about.md` home page (`layout: about`, selected work, timeline, recent news)
- `_pages/research.md` spatial optimization thrusts, GPU optimization, and local open-weight AI work
- `_pages/publications.html` bibliography sections driven by `keywords={refereed|trade|thesis}` in `_bibliography/papers.bib`
- `_pages/talks.md` renders `_data/talks.yml` (upcoming badge computed dynamically from build date)
- `_pages/teaching.md` renders `_data/teaching.yml` and `_data/advising.yml`
- `_pages/writing.md` renders `_data/writing.yml` (synced from `willk30.substack.com` by `scripts/sync_substack.py`)
- `_pages/cv.md` renders single-source CV from `_data/cv.yml`, `_bibliography/papers.bib`, `_data/teaching.yml`, `_data/advising.yml`, and `_data/talks.yml`; public PDF at `assets/pdf/Kirschenman_CV.pdf` and `files/Kirschenman_CV.pdf`
- `_pages/news.md` full news list; `_news/` items are inline announcements (`output: false`)
- `materials/` standalone self-hosted teaching decks/explainers (no YAML front matter so Jekyll copies verbatim)
- `files/`, `documents/` slide decks and posters linked from the CV PDF and talks (do not rename)
- `assets/css/main.scss` unified stylesheet (light default with neutral dark toggle, 3-size typographic scale, print CV rules)
- `assets/js/theme-init.js` and `assets/js/site.js` theme toggle, mobile nav, and BibTeX disclosure/copy

## Conventions and verification

- Keep `_bibliography/papers.bib`, `_data/teaching.yml`, `_data/advising.yml`, and `_data/talks.yml` as single sources of truth. When updating CV data, also update `cv-src/Kirschenman_CV.tex`, compile with `tectonic`, and copy to both `assets/pdf/Kirschenman_CV.pdf` and `files/Kirschenman_CV.pdf`.
- Keep all authored site copy in plain, active English following `~/.agents/skills/humanize/VOICE-RULES.md` (zero em dashes, straight quotes, zero "X, not Y" foils).
- Before pushing:
  1. `python3 scripts/sync_substack.py --non-fatal`
  2. `bundle exec jekyll build --trace`
  3. `python3 scripts/verify_site.py _site` (blocks on PII leaks, broken local links, empty/banned scripts, missing H1/canonical, or voice-rule violations)

## Plugins

Only the gems in `Gemfile` are used (`jekyll-scholar`, `jekyll-sitemap`, `jekyll-email-protect`).
