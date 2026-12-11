# contentpoet.hu

Réka Tóth's personal site (CV + business services), static HTML.

## Hungarian version: switched off (Dec 2026)
Only the English site is live. `hu.html`, `szolgaltatasok.html`, `kozossegi-media.html` and `hirdeteskezeles.html` are now redirects to their English pages, the HU switch is hidden and the sitemap lists English pages only. The Hungarian sources (`src/template_hu.html`, the `hu` copy in `svc_copy.py` / `price_copy.py`) are kept; to switch back, restore the four pages from git history and unhide the switch.

## Live files (repo root)
- `index.html` / `hu.html`: main page EN / HU
- `services.html` / `szolgaltatasok.html`: business services EN / HU
- `social-media.html` / `kozossegi-media.html`, `ppc.html` / `hirdeteskezeles.html`: package and pricing pages
- `reka-toth-cv.pdf`, `reka-toth-cv-full.pdf`, `og-image.jpg`, `robots.txt`, `sitemap.xml`

Images are inlined, so each HTML file works on its own. Any static host works (GitHub Pages, Netlify, or the contentpoet.hu hosting).

## Sources (`src/`)
- `template.html`, `template_hu.html` → `build.py` → `index.html`, `hu.html`
- `svc.py` + `svc_copy.py` → services pages; `price.py` + `price_copy.py` → pricing pages (also regenerates services)
- `cv.html`, `cv_full.html` → `pdf2.js` → CV PDFs
- `img/`, `logos/`: source images

The scripts write to `/mnt/project-files/contentpoet/`; change that path if you build locally.
