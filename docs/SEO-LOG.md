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

## 2026-12-16 — "SEO behtar karo" run
- .ae GSC (28d to 12-13) shows the biggest gap: /services/pergola-dubai gets 1,400+ impressions for "best pergola installation service" (pos 4.4) and "hire pergola installation" (pos 6.6) with 0 clicks. Supporting it from .us: new guide /guides/choose-pergola-installation-company-dubai/ (9 questions, 3 FAQs, FAQPage schema) with a contextual link to ecopergola.ae/services/pergola-dubai.
- Sitemap <lastmod> is now per page and only changes when that page's HTML changes (src/lastmod.json), instead of every page getting the build date.
- NUMBERS 2026-12-16: .us audit 38 pages, 0 issues | .us GSC 28d: 0 impr; inner pages still "unknown to Google" (homepage last crawl 2026-11-05) | .ae audit 50 pages: same 3 dup titles+desc, 4 short desc (need .ae cPanel) | .ae GSC 28d: "pergola dubai" 431 impr pos 13.2, "aluminium pergola dubai" 257+162 impr pos 12-18, "shower enclosure dubai" 370 impr pos 11-15.
- Same day, second batch: guide #2 /guides/pergola-zip-screens-dubai/ (3 FAQs) published early; homepage "Before you buy" section now links every guide directly (guides were 2 clicks deep, Google has not found inner pages yet).
- GSC (user's Chrome) 2026-12-16: Pages report = 18 indexed, 36 "Discovered - currently not indexed", 4 "Duplicate without user-selected canonical" (old ?lang=en/ar and index.php URLs), 1 404 (blog.php, crawled 12-10, now 301s). Sitemap resubmitted. Request indexing done for /, /guides/, /services/, /projects/, louvered, motorized, aluminium, pergola-cost, choose-installer and zip-screens guides. Added 301 for any ?lang= URL. Next: click "Validate fix" on the duplicate and 404 rows; request indexing for ~10 more inner pages per day.
