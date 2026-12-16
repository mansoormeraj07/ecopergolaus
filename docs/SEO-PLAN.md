# ecopergola.us — SEO plan and content schedule

## Starting point (launch, Dec 2026)

- 37 indexable pages: home, 6 pergola pages, 9 service pages, 8 area pages, 5 guides,
  projects, about, contact, privacy.
- Every page: unique title and meta description, canonical, Open Graph, breadcrumbs,
  JSON-LD (HomeAndConstructionBusiness, Service, FAQPage, Article, BreadcrumbList).
- sitemap.xml + robots.txt generated on every build.
- Fast static HTML, one CSS and one JS file, lazy images, https + caching in .htaccess.

## Important: the .us domain and Google

`.us` is a country-code domain. Google ties ccTLDs to their country, so by default it treats
ecopergola.us as a US site, and Search Console does not let you change the target country
for a ccTLD. The site's customers are in the UAE, so we compensate with strong UAE signals:

- `lang="en-AE"`, hreflang en-ae, geo meta tags, UAE address and +971 phone everywhere.
- LocalBusiness schema with Dubai address, coordinates and opening hours.
- Content written around Dubai communities and UAE conditions.

To actually rank in Dubai, these matter most (in order):
1. **Links from ecopergola.ae and ecosmartline.com** to ecopergola.us (footer or a
   "related site" link, plus links from relevant pergola pages). Easiest, strongest win.
2. **Google Business Profile**: the existing Eco Pergola profile can list one website.
   Keep ecopergola.ae as the main one; mention ecopergola.us only where natural.
3. Directory listings (Yellow Pages UAE, ConnectUAE, Houzz, ServiceMarket) with consistent
   name, address and phone.
4. Steady new content (schedule below).

Do **not** copy text from ecopergola.ae or ecosmartline.com. All three sites are the same
business; duplicated text means Google picks one and ignores the others.

## Platforms (off-site), legitimate only

| Platform | Action | Owner |
|---|---|---|
| Google Search Console | Verified (DNS), sitemap submitted 2026-12-07 | done |
| Bing Webmaster Tools | Sign in, "Import from Google Search Console" (covers Bing, Yahoo, DuckDuckGo) | Mansoor (2 min) |
| Google Business Profile | Keep the existing Eco Pergola listing; add photos monthly; posts linking to new guides | Mansoor |
| Apple Business Connect | Claim the business so it shows in Apple Maps | Mansoor |
| ecopergola.ae + ecosmartline.com | Footer link to ecopergola.us | Mansoor / web developer |
| UAE directories | Yellow Pages UAE (has a busy 'pergola' category), ConnectUAE, Houzz, ServiceMarket, Dubizzle services: same name, address, phone | Mansoor |
| Instagram / Facebook / LinkedIn / Pinterest | Share each new guide and real project photos, link to the page | Mansoor |

Never: bought backlinks, link farms, fake reviews, keyword stuffing, copied competitor text.
Reviews must come from real customers (ask happy clients to review on Google).

## Automated weekly run

A scheduled task runs every Monday morning (Dubai time). It alternates:
- odd weeks: write the next guide from the calendar below, build, push to `main` (goes live within 10 min);
- even weeks: refresh two existing pages (new FAQ, better title/description, internal links),
  check competitors' pages for topics we don't cover yet, add them to the calendar.
Each run appends a line to `docs/SEO-LOG.md`.

## Recurring tasks

| When | Task |
|---|---|
| Weekly (Mon) | Search Console: coverage errors, new queries, pages with impressions but low CTR |
| Every 2 weeks | Publish one new guide (topics below), rebuild, push |
| Monthly (1st) | Refresh 2 existing pages: update dates, add FAQs from real customer questions, improve titles where CTR is low |
| Monthly | Add any newly completed pergola project (real photos and facts only) |
| Quarterly | Check Core Web Vitals in Search Console and PageSpeed Insights; check backlinks; review area pages |

## Guide calendar (one every two weeks)

| # | Target date | Topic | Main keyword |
|---|---|---|---|
| 1 | 2026-12-08 ✅ | Bioclimatic pergola: what it is and how it works | bioclimatic pergola dubai |
| 1b | 2026-12-16 ✅ | How to choose a pergola installation company in Dubai | pergola installation dubai |
| 2 | 2026-12-16 ✅ | Zip screens for pergolas: shade, privacy and insects | pergola zip screens dubai |
| 3 | 2027-01-18 | Glass room vs pergola with glass sides | glass room dubai |
| 4 | 2027-02-01 | Roof terrace pergolas: wind, fixings and approvals | rooftop pergola dubai |
| 5 | 2027-02-15 | Pergola lighting ideas (LED, heaters, fans) | pergola lighting |
| 6 | 2027-03-01 | Pergolas for restaurants: getting outdoor seating ready for winter | restaurant pergola dubai |
| 7 | 2027-03-15 | Aluminium vs wooden pergola in UAE weather | aluminium vs wood pergola |
| 8 | 2027-03-29 | Car parking shades: aluminium pergola vs fabric | car parking shade dubai |
| 9 | 2027-04-12 | Pergola colours: matching RAL finishes to your villa | pergola colours |
| 10 | 2027-04-26 | Summer-proofing a terrace: misting, fans and shade | outdoor cooling dubai |
| 11 | 2027-05-10 | Pergola repair: signs your louvre motor or seals need service | pergola repair dubai |
| 12 | 2027-05-24 | Pergola ideas for townhouses with small gardens | townhouse pergola |

Topics competitors cover that we should add (from 2026-12-08 check): pergola design trends 2027, retractable roof vs louvered roof comparison, pergola for small balconies.

Added 2026-12-14 (competitor check: almada-me, dubaiclean, Dubizzle car-shade guide, Technal): recoating or repainting an old aluminium pergola ("pergola painting dubai"), louvre roof seals and leaks before the rainy season, tensile/fabric vs aluminium car shades for building car parks.

New area pages to add over time (with real local notes): Al Barsha, Tilal Al Ghaf, Mudon,
Al Furjan, The Springs & Meadows, Jumeirah Village, Business Bay, Abu Dhabi, Sharjah.

## How to add a guide

Add an entry to `GUIDES` in `src/data.py` (slug, date, img, alt, title, h1, desc, summary, body),
run `python3 src/build.py`, commit, push. The cron job publishes within 10 minutes and the
sitemap updates automatically.
