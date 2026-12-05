# willk30.github.io

Personal academic website for William Kirschenman, Assistant Professor of Operations Research at the Naval Postgraduate School. Built with [Jekyll](https://jekyllrb.com/) and `jekyll-scholar` with a restrained academic serif/sans design, and deployed to GitHub Pages via `.github/workflows/deploy.yml`.

Live site: https://willk30.github.io

## Structure

| What | Where |
|---|---|
| Home page bio and path | `_pages/about.md` |
| Research overview | `_pages/research.md` |
| Publications | `_bibliography/papers.bib` (venue badges in `_data/venues.yml`) |
| Teaching and thesis advising | `_data/teaching.yml` and `_data/advising.yml` (rendered on `/teaching/` and `/cv/`) |
| Talks | `_data/talks.yml` (rendered on `/talks/` and `/cv/`) |
| Writing and press | `_data/writing.yml` (synced daily from Substack via `scripts/sync_substack.py`) |
| CV page and public PDF | `_data/cv.yml`, `cv-src/Kirschenman_CV.tex`, `assets/pdf/Kirschenman_CV.pdf`, `files/Kirschenman_CV.pdf` |
| News items | `_news/YYYY-MM-DD-slug.md` (newest six show on Home; all show on `/news/`) |
| Teaching explainers | `materials/` (standalone HTML copied verbatim) |
| Slides and posters | `files/` and `documents/` |
| Styles and scripts | `assets/css/main.scss`, `assets/js/theme-init.js`, `assets/js/site.js` |

## Local development and verification

```bash
bundle install
python3 scripts/sync_substack.py --non-fatal
bundle exec jekyll build --trace
python3 scripts/verify_site.py _site
```

Ruby 3.3+ and Bundler are required for local Jekyll builds; Python 3 stdlib powers Substack syncing and pre-flight verification; Tectonic builds the sanitized public CV PDF from `cv-src/Kirschenman_CV.tex`.
