"""Export the current website to an A4 CV using its print stylesheet.

Setup: python -m pip install playwright && python -m playwright install chromium
Run from any directory: python scripts/export_pdf.py
"""

from pathlib import Path

from playwright.sync_api import sync_playwright


root = Path(__file__).resolve().parent.parent
destination = root / "cv-joao-moreira.pdf"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto((root / "index.html").as_uri(), wait_until="networkidle")
    page.emulate_media(media="print")
    page.evaluate("document.fonts.ready")
    page.pdf(
        path=str(destination),
        format="A4",
        print_background=True,
        prefer_css_page_size=True,
        tagged=True,
    )
    browser.close()

print(destination)
