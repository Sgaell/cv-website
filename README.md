# contentpoet.hu

Réka Tóth's personal site (CV + business services), static HTML.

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
