# Will Kirschenman

[Personal site](https://willk30.github.io) built with Jekyll and jekyll-scholar. GitHub Pages deploys from master through `.github/workflows/deploy.yml`. A pull request builds and verifies the site without deploying it.

## Build and check

Use Ruby 3.3, Bundler, Python 3 and Poppler. The site serves its own fonts and artwork.

```sh
bundle install
bundle exec jekyll build --trace
python3 scripts/verify_site.py _site --require-pdftotext
```

The verifier checks local paths and anchors, public contact information, page structure, copy and asset budgets. It reads PDF text and links, plus PowerPoint XML. Check screenshots and images separately.

## Editing

| Content | Source |
|---|---|
| Introduction | `_pages/about.md` and `_layouts/about.liquid` |
| Two packing layouts | `_data/packing.yml` and `_includes/packing.liquid` |
| Research | `_pages/research.md` |
| Papers, data and citations | `_bibliography/papers.bib` feeds Home, Research, Publications, Writing and CV |
| Teaching and advising | `_data/teaching.yml` and `_data/advising.yml` |
| Talks | `_data/talks.yml` |
| Interviews and press | `_data/writing.yml`. The Writing page links to Substack once. The optional archive script is outside the build. |
| CV | `_data/cv.yml` and the shared lists above. Keep `cv-src/Kirschenman_CV.tex` in sync. |
| News | `_news/` |
| Standalone guides | `materials/` |
| Downloads with stable URLs | `files/`, `assets/pdf/` |
| Layout and controls | `assets/css/main.scss`, `assets/js/theme-init.js` and `assets/js/site.js` |

Keep downloads under `/files/` or `/assets/pdf/`. GitHub Pages serves `/documents/` from a separate [repository](https://github.com/willk30/documents) with older copies.

After changing the CV, use Tectonic to update both copies. Check all pages before deploying.

```sh
tectonic --outdir assets/pdf cv-src/Kirschenman_CV.tex
cp assets/pdf/Kirschenman_CV.pdf files/Kirschenman_CV.pdf
```

## Artwork and sources

The six rectangles use the dimensions in Table 1 and the positions in Figure 1 of [Kirschenman et al. (2026)](https://doi.org/10.1002/nav.70087). The 700 by 350 container opens at the midpoint of the left side. Crate height is illustrative. The score comparison comes from Table 7 of the same paper.

The Monterey Bay contours come from [NOAA National Centers for Environmental Information, ETOPO 2022 15 Arc-Second Global Relief Model](https://doi.org/10.25921/fd45-gt74), accessed December 11, 2026. The SVG uses 100 m intervals, covering 122.53 to 121.67 degrees west and 36.42 to 37.05 degrees north.

Archivo and Brygada 1918 are distributed under the SIL Open Font License. See `assets/fonts/` for the licenses.
