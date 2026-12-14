# SEO log

| Date | Change |
|---|---|
| 2026-12-07 | Launch: 37 pages, Search Console verified, sitemap submitted (37 pages discovered) |
| 2026-12-08 | Guide: bioclimatic pergola Dubai. Homepage re-index requested in GSC. Competitor check: almada-me, Technal, Gibus, Yellow Pages UAE |

## 2026-12-10 — GSC "Duplicate without user-selected canonical"
- Cause: old PHP-site URLs still in Google (index.php = duplicate of /, plus about.php, contact.php, projects.php, products.php, blog-details.php?id=..., product-details.php?id=...).
- Fix: 301 redirects in .htaccess from old .php URLs (query dropped) to new pages; /index.html and /dir/index.html -> clean URL; 404 page no longer declares a canonical. Every indexable page keeps a self-referencing https non-www trailing-slash canonical; sitemap lists canonical URLs only.

## 2026-12-14 — weekly run (refresh)
- Refresh: /pergolas/car-parking-pergola-dubai/ (new title/desc for "car parking shade dubai", aluminium vs fabric section, 2 FAQs, links to cost guide + aluminium pergola) and /guides/pergola-maintenance-dubai/ (title now "Maintenance & Repair", coastal salt + motors/sensors sections, 3 FAQs with FAQPage schema, links to motorised, louvered, Palm Jumeirah). Guides now support optional FAQs.
- Calendar: +3 competitor topics (recoating, louvre roof leaks, tensile vs aluminium car shades).
- NUMBERS 2026-12-14: .us audit 38 pages, 0 issues | GSC 28d (to 12-11): 0 clicks, 0 impr | Google: homepage indexed (last crawl 2026-11-05, old site), inner pages "unknown to Google" | .ae audit 50 pages: 3 dup titles+desc (projects), 4 short desc | .ae ranks: not checked (OpenSEO credits 1) | next: guide #2 zip screens
