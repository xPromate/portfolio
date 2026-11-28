# João Moreira — Portfolio

Personal website: https://xpromate.github.io/portfolio/

Static HTML and CSS, with a dark theme, an illustrated avatar and a downloadable English CV. The PDF uses a light A4 layout and the original photograph.

## Preview

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/.

## Update

Edit `index.html` for content and `styles.css` for presentation. All asset paths are relative so the site works under `/portfolio/`.

The Download CV link serves `cv-joao-moreira.pdf`. After changing the content or print layout, regenerate the PDF:

```sh
python3 -m venv .venv
.venv/bin/pip install playwright
.venv/bin/python -m playwright install chromium
.venv/bin/python scripts/export_pdf.py
```

Chromium requires its system dependencies. On Linux, Playwright provides `python -m playwright install-deps chromium` for installing them with the necessary privileges. Alternatively, print the page to PDF in a browser using A4 paper, no headers or footers, and save it as `cv-joao-moreira.pdf`.

## Deployment

GitHub Pages publishes `main` from the repository root. The `.nojekyll` file keeps the website static; no build step is required. Push changes to `main` to update the site.
