# CV source

`Kirschenman_CV.tex` is the public CV source, kept in sync with `_data/cv.yml`, `_bibliography/papers.bib`, `_data/teaching.yml`, `_data/advising.yml`, and `_data/talks.yml`.

Compile with Tectonic (no external `resume.cls` required):

```bash
tectonic cv-src/Kirschenman_CV.tex
cp cv-src/Kirschenman_CV.pdf assets/pdf/Kirschenman_CV.pdf
cp cv-src/Kirschenman_CV.pdf files/Kirschenman_CV.pdf
rm cv-src/Kirschenman_CV.pdf
```

Public site policy: NPS email and website only. Never include street addresses, phone numbers, or office room numbers in the compiled public PDF.
