# SEO log

| Date | Change |
|---|---|
| 2026-12-07 | Launch: 37 pages, Search Console verified, sitemap submitted (37 pages discovered) |
| 2026-12-08 | Guide: bioclimatic pergola Dubai. Homepage re-index requested in GSC. Competitor check: almada-me, Technal, Gibus, Yellow Pages UAE |

## 2026-12-10 — GSC "Duplicate without user-selected canonical"
- Cause: old PHP-site URLs still in Google (index.php = duplicate of /, plus about.php, contact.php, projects.php, products.php, blog-details.php?id=..., product-details.php?id=...).
- Fix: 301 redirects in .htaccess from old .php URLs (query dropped) to new pages; /index.html and /dir/index.html -> clean URL; 404 page no longer declares a canonical. Every indexable page keeps a self-referencing https non-www trailing-slash canonical; sitemap lists canonical URLs only.
