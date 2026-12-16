#!/usr/bin/env python3
"""Static site generator for ecopergola.us.

    python3 src/build.py        -> writes the site into ./public

No third-party packages needed. Edit content in src/data.py, then rebuild,
commit and push; the server cron pulls public/ automatically.
"""
import html, json, os, re, shutil, datetime
from data import SITE, IMG, PROJECTS, PROCESS, AREAS_ALL, GENERAL_FAQ, PERGOLAS, SERVICES, AREAS, GUIDES, AE, AE_LINKS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "public")
BASE = SITE["url"]
TODAY = datetime.date.today().isoformat()
import hashlib
VER = hashlib.md5(b"".join(open(os.path.join(SRC, "assets", f), "rb").read() for f in ("css/site.css", "js/site.js"))).hexdigest()[:8]
# Google Search Console HTML-tag verification. Paste the content="" value here.
GSC_TOKEN = os.environ.get("GSC_TOKEN", "")
GA_ID = os.environ.get("GA_ID", "")  # optional GA4 id, e.g. G-XXXXXXX

esc = html.escape
def strip(s): return re.sub(r"<[^>]+>", "", s)
REMOTE = {}  # local path -> remote URL, mirrored on the server by deploy/pull.php
def localize(url):
    if not url.startswith("http"):
        return url
    if "unsplash.com/photo-" in url:
        name = re.search(r"photo-([\w-]+)", url).group(1) + ".jpg"
    else:
        name = url.rsplit("/", 1)[1].split("?")[0]
    local = "/assets/img/r/" + name
    REMOTE[local] = url
    return local
def img(key): return localize(IMG.get(key, key))

SVG = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4c-1-1.6-1.5-3.4-1.5-5.2 0-5.4 4.4-9.8 9.8-9.8 2.6 0 5.1 1 6.9 2.9 1.8 1.8 2.9 4.3 2.9 6.9 0 5.4-4.4 9.8-9.8 9.8zm8.4-18.2C18.1 1.3 15.2 0 12 0 5.5 0 .2 5.3.2 11.8c0 2.1.5 4.1 1.6 5.9L.1 24l6.5-1.7c1.7.9 3.6 1.4 5.6 1.4 6.5 0 11.8-5.3 11.8-11.8 0-3.2-1.2-6.1-3.6-8.3z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "arrow": '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "ne": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "mark": '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/><g fill="#b5874a"><rect x="6" y="8" width="20" height="2.6" rx="1" transform="rotate(-18 16 9.3)"/><rect x="6" y="14.7" width="20" height="2.6" rx="1" transform="rotate(-18 16 16)"/><rect x="6" y="21.4" width="20" height="2.6" rx="1" transform="rotate(-18 16 22.7)"/></g></svg>',
}

NAV = [
  ("Pergolas", "/pergolas/", [(p["short"], "/pergolas/%s/" % p["slug"]) for p in PERGOLAS]),
  ("Services", "/services/", [(s["short"], "/services/%s/" % s["slug"]) for s in SERVICES]),
  ("Projects", "/projects/", None),
  ("Areas", "/areas/", None),
  ("Guides", "/guides/", None),
  ("About", "/about/", None),
  ("Contact", "/contact/", None),
]

SITEMAP = []  # (path, priority)
HASHES = {}  # path -> md5 of the built page, for honest <lastmod> dates
LASTMOD_FILE = os.path.join(SRC, "lastmod.json")

def logo():
    return ('<a class="logo" href="/" aria-label="Eco Pergola home">%s<span>Eco Pergola<small>Dubai · Since 2015</small></span></a>' % SVG["mark"]) if False else \
           ('<a class="logo" href="/" aria-label="Eco Pergola home">%s<span>Eco Pergola<small>Aluminium · Glass · Dubai</small></span></a>' % SVG["mark"])

def header(path):
    items = []
    for label, href, sub in NAV:
        cur = ' aria-current="page"' if path.startswith(href) else ""
        if sub:
            subl = "".join('<li><a href="%s">%s</a></li>' % (h, esc(l)) for l, h in sub)
            items.append('<li class="has-sub"><a href="%s"%s>%s</a><ul class="sub">%s</ul></li>' % (href, cur, label, subl))
        else:
            items.append('<li><a href="%s"%s>%s</a></li>' % (href, cur, label))
    drawer = []
    for label, href, sub in NAV:
        s = ""
        if sub:
            s = '<ul class="drawer-sub">' + "".join('<li><a href="%s">%s</a></li>' % (h, esc(l)) for l, h in sub) + "</ul>"
        drawer.append('<li><a href="%s">%s</a>%s</li>' % (href, label, s))
    return """<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
%s
<nav aria-label="Main"><ul class="menu">%s</ul></nav>
<div class="nav-cta"><a class="nav-phone" href="tel:%s">%s</a><a class="btn" href="/contact/">Free site visit %s</a>
<button class="burger" data-drawer aria-expanded="false" aria-controls="drawer" aria-label="Open menu"><span></span><span></span><span></span></button></div>
</div></header>
<div class="drawer" id="drawer" aria-hidden="true"><button class="drawer-close" data-drawer aria-label="Close menu">&times;</button>
<ul>%s</ul>
<a class="btn btn--wa" href="%s">%s WhatsApp %s</a>
</div>""" % (logo(), "".join(items), SITE["phone"], SITE["phone_display"], SVG["arrow"], "".join(drawer), SITE["wa"], SVG["wa"], SITE["phone_display"])

def footer():
    pl = "".join('<li><a href="/pergolas/%s/">%s</a></li>' % (p["slug"], esc(p["short"])) for p in PERGOLAS)
    sv = "".join('<li><a href="/services/%s/">%s</a></li>' % (s["slug"], esc(s["short"])) for s in SERVICES[:6])
    sis = " · ".join('<a href="%s" rel="noopener">%s</a>' % (u, n) for n, u in SITE["sister"] if "ecopergola.ae" not in u)
    return """<aside class="mainsite" aria-label="Our main website"><div class="wrap"><p><b>Eco Pergola's main website is <a href="https://ecopergola.ae/">ecopergola.ae</a>.</b> This site, ecopergola.us, is one of our sister sites. For our full range of <a href="https://ecopergola.ae/services/pergola-dubai">pergolas in Dubai</a>, completed <a href="https://ecopergola.ae/projects">projects</a> and the latest <a href="https://ecopergola.ae/guides">guides</a>, visit ecopergola.ae.</p></div></aside>
<footer class="site-footer"><div class="wrap">
<div class="f-top">
<div>%s
<p>Pergolas, aluminium and glass works designed, fabricated and installed by our own team from Al Quoz, Dubai.</p>
<p>%s, Dubai, UAE<br>P.O. Box %s<br>%s</p>
<p><a href="tel:%s">%s</a> (call &amp; WhatsApp)<br><a href="mailto:%s">%s</a></p>
</div>
<div><h2>Pergolas</h2><ul>%s</ul></div>
<div><h2>Services</h2><ul>%s<li><a href="/services/">All services</a></li></ul></div>
<div><h2>Company</h2><ul><li><a href="/about/">About</a></li><li><a href="/projects/">Projects</a></li><li><a href="/areas/">Areas we serve</a></li><li><a href="/guides/">Guides</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy-policy/">Privacy</a></li></ul></div>
</div>
<div class="f-big" aria-hidden="true">Eco Pergola</div>
<div class="f-bottom"><span>&copy; <span data-year>%s</span> %s. All rights reserved.</span><span>Main website: <a href="https://ecopergola.ae/">ecopergola.ae</a> · Sister brand: %s</span><span>Developed by <a href="https://heptix.ae/" target="_blank" rel="noopener">Heptix Technologies</a> &middot; <a href="tel:+971589021050">+971 58 902 1050</a></span></div>
</div></footer>
<a class="fab" href="%s" aria-label="Chat on WhatsApp" rel="noopener">%s</a>
<nav class="mbar" aria-label="Quick contact"><a href="tel:%s">%sCall</a><a class="wa" href="%s" rel="noopener">%sWhatsApp</a><a href="/contact/">%sQuote</a></nav>""" % (
        logo(), SITE["street"], SITE["pobox"], SITE["hours"], SITE["phone"], SITE["phone_display"], SITE["email"], SITE["email"],
        pl, sv, datetime.date.today().year, SITE["legal"], sis, SITE["wa"], SVG["wa"], SITE["phone"], SVG["phone"], SITE["wa"], SVG["wa"], SVG["mail"])

def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "@id": BASE + "/#business",
        "name": SITE["name"],
        "legalName": SITE["legal"],
        "url": BASE + "/",
        "logo": BASE + "/assets/img/logo.svg",
        "image": BASE + img("louvered"),
        "telephone": SITE["phone"],
        "email": SITE["email"],
        "address": {"@type": "PostalAddress", "streetAddress": SITE["street"], "addressLocality": "Dubai",
                    "addressRegion": "Dubai", "postOfficeBoxNumber": SITE["pobox"], "addressCountry": "AE"},
        "geo": {"@type": "GeoCoordinates", "latitude": SITE["geo"][0], "longitude": SITE["geo"][1]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "08:00", "closes": "18:00"}],
        "areaServed": [{"@type": "City", "name": "Dubai"}, {"@type": "Country", "name": "United Arab Emirates"}],
        "sameAs": [u for _, u in SITE["sister"]],
        "parentOrganization": {"@type": "Organization", "name": "Eco Pergola", "url": "https://ecopergola.ae/"},
        "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": n}
                           for n in ["ISO 9001:2015", "ISO 14001:2015", "ISO 45001:2018"]],
    }

def crumbs_schema(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(trail)]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def page(path, title, desc, body, schema=None, image=None, light=False, noindex=False, prio="0.7", og_type="website"):
    url = BASE + path
    image = image or img("louvered")
    if image.startswith("/"): image = BASE + image
    schemas = [org_schema()] + (schema or [])
    ld = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schemas).replace('"/assets/img/', '"' + BASE + '/assets/img/')
    gsc = '<meta name="google-site-verification" content="%s">' % esc(GSC_TOKEN) if GSC_TOKEN else ""
    ga = ""
    if GA_ID:
        ga = ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script><script>window.dataLayer=window.dataLayer||[];'
              'function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","%s");</script>') % (GA_ID, GA_ID)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    doc = """<!doctype html>
<html lang="en-AE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="%(robots)s">
%(canon)s
<meta name="geo.region" content="AE-DU"><meta name="geo.placename" content="Dubai">
<meta property="og:type" content="%(ogt)s"><meta property="og:site_name" content="Eco Pergola">
<meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s"><meta property="og:image" content="%(image)s"><meta property="og:locale" content="en_AE">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12171a">
<meta name="msvalidate.01" content="2725906AF4D955A384011A9A158DD5C8">
%(gsc)s
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css?v=%(ver)s">
<script>document.documentElement.classList.add('js')</script>
%(ld)s
%(ga)s
</head>
<body class="%(bodycls)s">
%(header)s
<main id="main">
%(body)s
</main>
%(footer)s
<script src="/assets/js/site.js?v=%(ver)s" defer></script>
</body>
</html>
""" % dict(title=esc(title), desc=esc(desc), robots=robots, url=url, canon=("" if path.endswith(".html") else '<link rel="canonical" href="%s">\n<link rel="alternate" hreflang="en-ae" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">' % (url, url, url)), image=image, gsc=gsc, ld=ld, ga=ga, ver=VER,
           bodycls="page-light" if light else "", header=header(path), body=body, footer=footer(), ogt=og_type)
    write(path, doc)
    if not noindex:
        SITEMAP.append((path, prio))
        HASHES[path] = hashlib.md5(doc.encode("utf-8")).hexdigest()

def write(path, content):
    if path.endswith("/"):
        f = os.path.join(OUT, path.strip("/"), "index.html")
    else:
        f = os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(content)

# ---------------------------------------------------------------- components
def crumbs_html(trail):
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>%s</ol></nav>' % "".join(
        ('<li><a href="%s">%s</a></li>' % (u, esc(n))) if i < len(trail) - 1 else '<li aria-current="page">%s</li>' % esc(n)
        for i, (n, u) in enumerate(trail))

def phero(trail, h1, lead, image, alt, eyebrow=None):
    eb = '<span class="eyebrow">%s</span>' % eyebrow if eyebrow else ""
    return """<section class="phero"><div class="bg parallax"><img src="%s" alt="%s" width="1600" height="900" fetchpriority="high"></div>
<div class="wrap">%s%s<h1 data-lines>%s</h1><p class="lead" data-reveal style="--d:.3s">%s</p>
<div class="hero-actions" data-reveal style="--d:.45s"><a class="btn btn--light" href="/contact/">Book a free site visit %s</a><a class="btn btn--ghost" href="%s" rel="noopener">%s WhatsApp</a></div>
</div></section>""" % (img(image), esc(alt), crumbs_html(trail), eb, h1, lead, SVG["arrow"], SITE["wa"], SVG["wa"])

def faq_html(faqs, title="Questions we get asked"):
    items = "".join('<details><summary>%s<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>%s</p></div></details>' % (esc(q), esc(a)) for q, a in faqs)
    return '<h2>%s</h2><div class="faq">%s</div>' % (title, items)

def cta(title="Let’s shade<br>your <em>terrace</em>", text="Free site visit across Dubai. Written, itemised quote with a drawing. Fabricated in Al Quoz, installed by our own crew."):
    return """<section class="cta"><div class="cta-bg parallax"><img src="%s" alt="" loading="lazy" width="1600" height="900"></div><div class="cta-lines" aria-hidden="true"></div>
<div class="wrap"><span class="eyebrow">Free site visit</span><h2 data-lines>%s</h2><p class="lead" style="color:rgba(244,240,232,.8)" data-reveal>%s</p>
<div class="cta-actions" data-reveal><a class="btn btn--light" href="/contact/">Request a quote %s</a><a class="btn btn--wa" href="%s" rel="noopener">%s %s</a><a class="btn btn--ghost" href="tel:%s">%s Call</a></div></div></section>""" % (
        img("villa_dusk"), title, text, SVG["arrow"], SITE["wa"], SVG["wa"], SITE["phone_display"], SITE["phone"], SVG["phone"])

def card(href, image, alt, title, text, n=None):
    num = '<span class="card-num">%s</span>' % n if n else ""
    return '<a class="card" href="%s" data-reveal>%s<img src="%s" alt="%s" loading="lazy" width="800" height="1000"><span class="go">%s</span><div class="card-body"><h3>%s</h3><p>%s</p></div></a>' % (
        href, num, img(image), esc(alt), SVG["ne"], esc(title), esc(text))

def process_html():
    steps = "".join('<li class="step"><span class="dot">%02d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, t, d) for i, (t, d) in enumerate(PROCESS))
    return """<section class="sec sec--dark"><div class="wrap process">
<div class="process-sticky"><span class="eyebrow">How we work</span><h2 data-lines>From first visit<br>to first <em>evening</em><br>outside</h2>
<p class="lead">One team from survey to aftercare. No subcontracted fabrication, no handing you between companies.</p>
<a class="btn btn--light" href="/contact/">Book the site visit %s</a></div>
<ol class="steps"><span class="bar" aria-hidden="true"></span>%s</ol></div></section>""" % (SVG["arrow"], steps)

def ae_link(slug, lead="For more detail, photos and project examples, see our"):
    if slug not in AE_LINKS:
        return ""
    path, anchor = AE_LINKS[slug]
    return '<p class="ae-ref">%s <a href="%s%s">%s</a>.</p>' % (lead, AE, path, esc(anchor))

def aside_box(related_links):
    rel = "".join('<li><a href="%s">%s <span>&rarr;</span></a></li>' % (h, esc(t)) for t, h in related_links)
    return """<aside class="aside"><div class="box"><h3>Free site visit</h3><p>We measure, check fixing points and advise. Then you get a written quote with a drawing.</p>
<a class="btn btn--light" href="/contact/">Request a visit %s</a><a class="btn btn--wa" href="%s" rel="noopener">%s WhatsApp</a>
<p style="margin:16px 0 0;font-size:14px">Or call <a href="tel:%s">%s</a><br>%s</p></div>
<div class="box box--light"><h3>Related</h3><ul>%s</ul></div></aside>""" % (SVG["arrow"], SITE["wa"], SVG["wa"], SITE["phone"], SITE["phone_display"], SITE["hours"], rel)

def marquee():
    links = "".join('<span><a href="/areas/%s/">%s</a></span>' % (a["slug"], a["name"]) for a in AREAS)
    others = "".join("<span>%s</span>" % n for n in AREAS_ALL if n not in [a["name"] for a in AREAS])
    t = links + others
    return '<div class="marquee" aria-label="Areas we serve"><div class="marquee-track">%s%s</div></div>' % (t, t.replace('<a ', '<a tabindex="-1" aria-hidden="true" '))

# ---------------------------------------------------------------- pages
def build_home():
    cards = "".join(card("/pergolas/%s/" % p["slug"], p["img"], p["alt"], p["short"], p["card"], "%02d" % (i + 1)) for i, p in enumerate(PERGOLAS))
    proj = "".join('<figure data-reveal><a href="%s/projects/%s"><div class="reveal-img"><img src="%s" alt="%s, %s" loading="lazy" width="900" height="675"></div></a><figcaption><b>%s</b><span class="muted">%s · %s</span></figcaption></figure>' % (
        AE, sl, localize(u), esc(n), esc(c), esc(n), esc(c), esc(l)) for sl, n, c, l, u in PROJECTS[:5])
    louvres = "<i></i>" * 12
    blades = "<i></i>" * 14
    body = """
<section class="hero">
  <div class="hero-media"><img src="%(hero)s" alt="Louvered aluminium pergola on a waterfront terrace in Dubai" width="1920" height="1080" fetchpriority="high"></div>
  <div class="louvres" aria-hidden="true">%(louvres)s</div>
  <div class="wrap hero-inner">
    <span class="eyebrow" data-reveal>Pergolas · Aluminium · Glass — Dubai</span>
    <h1 data-lines>Shade, made<br>to <em>measure</em><br>in Dubai</h1>
    <p class="lead" data-reveal style="--d:.35s">Louvered, motorised, glass and fixed aluminium pergolas, designed, fabricated in our Al Quoz workshop and installed by our own crew across Dubai and the UAE.</p>
    <div class="hero-actions" data-reveal style="--d:.5s"><a class="btn btn--light" href="/contact/">Book a free site visit %(arrow)s</a><a class="btn btn--wa" href="%(wa)s" rel="noopener">%(waicon)s WhatsApp %(phone)s</a></div>
    <div class="hero-meta" data-reveal style="--d:.65s"><div><b>10+ yrs</b>in UAE construction</div><div><b>100+</b>clients served</div><div><b>ISO</b>9001 · 14001 · 45001</div><div><b>Al Quoz</b>own workshop</div></div>
  </div>
  <div class="scroll-cue" aria-hidden="true">Scroll</div>
</section>

<section class="sec"><div class="wrap split-2">
  <div><span class="eyebrow">Eco Pergola</span><p class="statement">An outdoor room you can use in July as well as January. That is what a good pergola does in Dubai, and it is all we think about.</p></div>
  <div data-reveal style="--d:.2s"><p class="lead">We are an aluminium and glass contractor based in Al Quoz Industrial Area 3. We measure, draw, fabricate, powder coat and install, so the people who visit your villa are the people who build your pergola.</p>
  <p>Our pergolas sit over pool decks in Dubai Hills, roof terraces in the Marina and restaurant terraces across the city. We also make the doors, windows, glass balustrades and skylights around them, so everything matches.</p>
  <a class="link-arrow" href="/about/">About the company %(arrow)s</a></div>
</div></section>

<section class="sec sec--sand"><div class="wrap split-2">
  <div><span class="eyebrow">Our main website</span><h2 data-lines>Eco Pergola UAE:<br><em>ecopergola.ae</em></h2></div>
  <div data-reveal style="--d:.2s"><p class="lead">The main website of Eco Pergola is <a href="https://ecopergola.ae/">ecopergola.ae</a>. This site and our other sister sites are run by the same company, Eco Pergola Technical Services LLC in Al Quoz, Dubai.</p>
  <p>On the main site you will find every service we offer, all completed projects with photos, and new guides each month:</p>
  <ul>
  <li><a href="https://ecopergola.ae/services/pergola-dubai">Pergola company in Dubai</a>: design, fabrication and installation</li>
  <li><a href="https://ecopergola.ae/services/louvered-pergola-dubai">Louvered pergolas in Dubai</a> with adjustable aluminium roof blades</li>
  <li><a href="https://ecopergola.ae/services/motorized-pergola-dubai">Motorised pergolas</a>, <a href="https://ecopergola.ae/services/glass-roof-pergola-dubai">glass roof pergolas</a> and <a href="https://ecopergola.ae/services/car-parking-pergola-dubai">car parking shades</a></li>
  <li><a href="https://ecopergola.ae/projects">Completed pergola, glass and aluminium projects</a> across the UAE</li>
  <li><a href="https://ecopergola.ae/guides">Pergola guides</a> on cost, approvals and maintenance</li>
  </ul>
  <a class="btn" href="https://ecopergola.ae/">Visit ecopergola.ae %(arrow)s</a></div>
</div></section>

<section class="sec sec--tight" style="padding-top:0"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Pergolas</span><h2 data-lines>Six ways<br>to cover a <em>terrace</em></h2></div><p class="lead" data-reveal>From bioclimatic roofs that rotate to about 135° to simple slatted car shades. All aluminium, all made to measure, all fitted by us.</p></div>
  <div class="rail">%(cards)s</div>
</div></section>

<section class="sec sec--sand"><div class="wrap demo">
  <div class="demo-stage" role="img" aria-label="Animated louvered pergola roof">
    <div class="demo-sun"></div><div class="demo-rays"></div><div class="demo-frame"></div><div class="demo-roof">%(blades)s</div>
    <svg class="demo-furn" viewBox="0 0 300 90" aria-hidden="true"><g fill="currentColor"><rect x="20" y="40" width="90" height="8" rx="3"/><rect x="26" y="48" width="4" height="32"/><rect x="100" y="48" width="4" height="32"/><path d="M120 80V55q0-10 10-10h40q10 0 10 10v25h-6V62h-48v18z"/><rect x="190" y="38" width="80" height="6" rx="3"/><rect x="228" y="44" width="4" height="36"/><rect x="214" y="78" width="32" height="3"/></g></svg>
    <div class="demo-shade"></div><div class="demo-floor"></div>
  </div>
  <div>
    <span class="eyebrow">Try it</span><h2 data-lines>One roof,<br><em>every</em> season</h2>
    <p class="lead" data-reveal>Drag the slider to turn the blades of a louvered pergola. Closed for shade and light rain, open for airflow and winter sun.</p>
    <div class="demo-ctrl" data-reveal><label for="blade"><span>Blade angle</span><span class="demo-read" id="blade-read">0°</span></label>
    <input id="blade" type="range" min="0" max="135" value="0" step="1"><p id="blade-note" class="muted" aria-live="polite"></p></div>
    <a class="link-arrow" href="/pergolas/louvered-pergola-dubai/">Louvered pergolas %(arrow)s</a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Why us</span><h2 data-lines>Built by the people<br>who <em>measured</em> it</h2></div><p class="lead" data-reveal>Plain advantages of working with a contractor that fabricates in Dubai.</p></div>
  <div class="features">
    <div class="feature" data-reveal><span class="n">01</span><h3>Own workshop in Al Quoz</h3><p>Cutting, assembly and powder coating under one roof, a short drive from most sites.</p></div>
    <div class="feature" data-reveal style="--d:.1s"><span class="n">02</span><h3>Own installation crew</h3><p>The team that installs is the team we trained. Safety follows ISO 45001 procedures.</p></div>
    <div class="feature" data-reveal style="--d:.2s"><span class="n">03</span><h3>Drawings for approval</h3><p>We prepare the drawings most communities ask for before a pergola goes up.</p></div>
    <div class="feature" data-reveal><span class="n">04</span><h3>Recognised systems</h3><p>We work with aluminium systems from Schüco, Gutmann, Alumil, EFP by Kömmerling and Altest.</p></div>
    <div class="feature" data-reveal style="--d:.1s"><span class="n">05</span><h3>Itemised quotes</h3><p>A written quote with a drawing, so you can see exactly what you are paying for.</p></div>
    <div class="feature" data-reveal style="--d:.2s"><span class="n">06</span><h3>Aftercare and repairs</h3><p>We service motors, seals, gutters and lighting, including pergolas built by others.</p></div>
  </div>
</div></section>

%(process)s

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Selected work</span><h2 data-lines>Recent <em>projects</em></h2></div><p class="lead" data-reveal>Pergolas, curtain walls, doors, windows and handrails for villas, buildings and restaurants. <a href="/projects/">See all projects</a>.</p></div>
  <div class="pgrid">%(proj)s</div>
</div></section>

<section class="sec sec--sand"><div class="wrap grid-2">
  <div class="reveal-img parallax" style="aspect-ratio:4/5"><img src="%(lifestyle)s" alt="Shaded patio with seating and a view of the pool" loading="lazy" width="900" height="1125"></div>
  <div><span class="eyebrow">Beyond pergolas</span><h2 data-lines>The whole<br>outdoor <em>front</em></h2>
  <p class="lead" data-reveal>A pergola rarely stands alone. We also make the pieces around it, in the same workshop and the same finish.</p>
  <ul class="chips" data-reveal><li><a href="/services/aluminium-doors-windows-dubai/">Doors &amp; windows</a></li><li><a href="/services/glass-handrails-dubai/">Glass handrails</a></li><li><a href="/services/skylights-dubai/">Skylights</a></li><li><a href="/services/curtain-walls-dubai/">Curtain walls</a></li><li><a href="/services/aluminium-louvers-dubai/">Louvers</a></li><li><a href="/services/cladding-dubai/">Cladding</a></li><li><a href="/services/glass-partitions-dubai/">Glass partitions</a></li><li><a href="/services/shower-enclosures-dubai/">Shower enclosures</a></li></ul>
  <a class="link-arrow" href="/services/">All services %(arrow)s</a></div>
</div></section>

<section class="sec sec--tight"><div class="wrap">
  <div class="trust" data-reveal>
    <div><b data-count="10" data-suffix="+">10+</b><span>years in UAE construction</span></div>
    <div><b data-count="100" data-suffix="+">100+</b><span>clients served</span></div>
    <div><b data-count="10">10</b><span>specialist services under one roof</span></div>
    <div><b data-count="3">3</b><span>ISO certifications (9001, 14001, 45001)</span></div>
  </div>
  <div class="brands" aria-label="Aluminium systems we work with"><span>SCHÜCO</span><span>GUTMANN</span><span>ALUMIL</span><span>EFP BY KÖMMERLING</span><span>ALTEST</span></div>
</div></section>

%(marquee)s

<section class="sec"><div class="wrap split-2">
  <div><span class="eyebrow">Guides</span><h2 data-lines>Before you <em>buy</em></h2><p class="lead" data-reveal>Straight answers on cost, approvals and which roof suits you.</p><ul class="guide-links" style="margin:1.2em 0 1.6em;padding-left:1.1em;line-height:1.9">%(glinks)s</ul><a class="link-arrow" href="/guides/">All guides %(arrow)s</a></div>
  <div data-reveal>%(faq)s</div>
</div></section>

%(cta)s
""" % dict(hero=img("waterfront"), louvres=louvres, blades=blades, arrow=SVG["arrow"], wa=SITE["wa"], waicon=SVG["wa"],
           phone=SITE["phone_display"], cards=cards, process=process_html(), proj=proj, lifestyle=img("patio_pool"),
           marquee=marquee(), faq=faq_html(GENERAL_FAQ, "Common questions"), cta=cta(),
           glinks="".join('<li><a href="/guides/%s/">%s</a></li>' % (g["slug"], esc(g["title"])) for g in GUIDES))
    page("/", "Pergolas Dubai | Louvered & Aluminium Pergolas | Eco Pergola",
         "Louvered, motorised, glass-roof and fixed aluminium pergolas in Dubai, made in Al Quoz and fitted by our own crew. Free site visit: +971 55 339 9107.",
         body, schema=[faq_schema(GENERAL_FAQ), {"@context": "https://schema.org", "@type": "WebSite", "name": "Eco Pergola", "url": BASE + "/"}],
         prio="1.0")

def build_detail(item, section, section_name):
    path = "/%s/%s/" % (section, item["slug"])
    trail = [("Home", "/"), (section_name, "/%s/" % section), (item["short"], path)]
    lookup = {p["slug"]: ("/pergolas/%s/" % p["slug"], p["short"]) for p in PERGOLAS}
    lookup.update({s["slug"]: ("/services/%s/" % s["slug"], s["short"]) for s in SERVICES})
    rel = [(lookup[r][1], lookup[r][0]) for r in item["related"] if r in lookup] + [("Areas we serve", "/areas/"), ("Pergola cost guide", "/guides/pergola-cost-dubai/")]
    relcards = "".join(card(lookup[r][0], next(x for x in PERGOLAS + SERVICES if x["slug"] == r)["img"], lookup[r][1],
                            lookup[r][1], next(x for x in PERGOLAS + SERVICES if x["slug"] == r)["card"]) for r in item["related"] if r in lookup)
    body = phero(trail, item["h1"], item["lead"], item["img"], item["alt"], section_name) + """
<section class="sec"><div class="wrap layout"><article class="prose">
<figure class="reveal-img" style="aspect-ratio:16/9;margin-top:0"><img src="%s" alt="%s" loading="lazy" width="1600" height="900"></figure>
%s
%s
%s
</article>%s</div></section>
%s
<section class="sec sec--sand"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Also consider</span><h2 data-lines>Related <em>options</em></h2></div></div><div class="rail">%s</div></div></section>
%s""" % (img(item["img"]), esc(item["alt"]), item["body"], ae_link(item["slug"]), faq_html(item["faqs"]), aside_box(rel),
         process_html() if section == "pergolas" else "", relcards, cta())
    service = {"@context": "https://schema.org", "@type": "Service", "name": strip(item["h1"]).replace("  ", " "),
               "serviceType": item["short"], "description": item["desc"], "provider": {"@id": BASE + "/#business"},
               "areaServed": {"@type": "City", "name": "Dubai"}, "image": img(item["img"]), "url": BASE + path}
    page(path, item["title"], item["desc"], body, schema=[service, crumbs_schema(trail), faq_schema(item["faqs"])],
         image=img(item["img"]), prio="0.9" if section == "pergolas" else "0.7")

def build_hub(section, name, items, h1, lead, image, title, desc, intro):
    path = "/%s/" % section
    trail = [("Home", "/"), (name, path)]
    cards = "".join(card("/%s/%s/" % (section, x["slug"]), x["img"], x["alt"], x["short"], x["card"], "%02d" % (i + 1)) for i, x in enumerate(items))
    body = phero(trail, h1, lead, image, "", name) + """
<section class="sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">%s</span><h2 data-lines>Choose a <em>starting</em> point</h2></div><p class="lead" data-reveal>%s</p></div>
<div class="rail">%s</div></div></section>%s%s""" % (name, intro, cards, process_html() if section == "pergolas" else "", cta())
    page(path, title, desc, body, schema=[crumbs_schema(trail)], prio="0.9")

def build_areas():
    trail = [("Home", "/"), ("Areas we serve", "/areas/")]
    grid = "".join('<a href="/areas/%s/">%s<span>&rarr;</span></a>' % (a["slug"], a["name"]) for a in AREAS)
    others = ", ".join(n for n in AREAS_ALL if n not in [a["name"] for a in AREAS])
    body = phero(trail, "Pergolas across<br><em>Dubai</em> and the UAE", "We are based in Al Quoz Industrial Area 3, a short drive from most Dubai communities. Projects elsewhere in the UAE are welcome on request.", "villa_pool", "", "Areas we serve") + """
<section class="sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Communities</span><h2 data-lines>Where we <em>work</em></h2></div>
<p class="lead" data-reveal>Each community has its own plot sizes, exposure and approval process. Pick yours for notes on what usually works there.</p></div>
<div class="area-grid">%s</div><p class="mt-l muted">We also regularly work in %s, and across the wider UAE on request.</p></div></section>%s""" % (grid, others, cta())
    page("/areas/", "Areas We Serve in Dubai | Pergola Installation | Eco Pergola",
         "Pergola, aluminium and glass installation across Dubai: Palm Jumeirah, Dubai Hills, Arabian Ranches, Emirates Hills, Jumeirah, Dubai Marina and more.", body,
         schema=[crumbs_schema(trail)], prio="0.8")
    for a in AREAS:
        path = "/areas/%s/" % a["slug"]
        t = trail + [(a["name"], path)]
        pts = "".join("<li>%s</li>" % p for p in a["points"])
        faqs = [("Do you install pergolas in %s?" % a["name"], "Yes. We visit, measure and quote free of charge, then fabricate in Al Quoz and install with our own crew."),
                ("Do I need approval for a pergola in %s?" % a["name"], a["approval"])] + GENERAL_FAQ[1:2] + GENERAL_FAQ[3:4]
        pcards = "".join(card("/pergolas/%s/" % p["slug"], p["img"], p["alt"], p["short"], p["card"]) for p in PERGOLAS[:3])
        body = phero(t, "Pergolas in<br><em>%s</em>" % a["name"], a["intro"], a["img"], "Villa in %s" % a["name"], "Areas we serve") + """
<section class="sec"><div class="wrap layout"><article class="prose">
<h2>What works well in %s</h2><ul>%s</ul>
<h2>Approvals</h2><p>%s</p>
<h2>How a project runs</h2><p>We start with a free site visit in %s, then send a written quote with a drawing. After approval, the pergola is fabricated in our Al Quoz workshop and installed by our own crew, usually in two to four days on site for a typical villa pergola.</p>
<p>Besides pergolas we also handle <a href="/services/aluminium-doors-windows-dubai/">aluminium doors and windows</a>, <a href="/services/glass-handrails-dubai/">glass handrails</a> and <a href="/services/skylights-dubai/">skylights</a> in %s.</p>
%s</article>%s</div></section>
<section class="sec sec--sand"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Popular here</span><h2 data-lines>Pergola <em>types</em></h2></div></div><div class="rail">%s</div></div></section>%s""" % (
            a["name"], pts, a["approval"], a["name"], a["name"], faq_html(faqs),
            aside_box([("Louvered pergolas", "/pergolas/louvered-pergola-dubai/"), ("Motorised pergolas", "/pergolas/motorized-pergola-dubai/"), ("Pergola approval guide", "/guides/pergola-approval-noc-dubai/"), ("All areas", "/areas/")]),
            pcards, cta())
        svc = {"@context": "https://schema.org", "@type": "Service", "name": "Pergola installation in %s" % a["name"], "serviceType": "Pergola installation",
               "provider": {"@id": BASE + "/#business"}, "areaServed": {"@type": "Place", "name": "%s, Dubai" % a["name"]}, "url": BASE + path}
        page(path, ("Pergolas %s | Louvered & Aluminium Pergolas" if len(a["name"]) <= 16 else "Pergolas %s | Louvered & Aluminium") % a["name"],
             "Pergola installation in %s, Dubai: louvered, motorised and fixed aluminium pergolas made in Al Quoz, with approval drawings. Free site visit." % a["name"],
             body, schema=[svc, crumbs_schema(t), faq_schema(faqs)], image=img(a["img"]), prio="0.7")

def build_guides():
    trail = [("Home", "/"), ("Guides", "/guides/")]
    gl = "".join('<a class="gcard" href="/guides/%s/" data-reveal><div class="reveal-img"><img src="%s" alt="%s" loading="lazy" width="900" height="600"></div><time datetime="%s">%s</time><h3>%s</h3><p>%s</p></a>' % (
        g["slug"], img(g["img"]), esc(g["alt"]), g["date"], datetime.date.fromisoformat(g["date"]).strftime("%d %b %Y"), esc(g["title"]), esc(g["summary"])) for g in sorted(GUIDES, key=lambda x: x["date"], reverse=True))
    body = phero(trail, "Pergola <em>guides</em>", "Plain advice on choosing, approving and looking after a pergola in Dubai.", "villa_glass", "", "Guides") + \
        '<section class="sec"><div class="wrap"><h2 class="sr-only">All guides</h2><div class="glist">%s</div></div></section>%s' % (gl, cta())
    page("/guides/", "Pergola Guides Dubai | Cost, Approval & Care | Eco Pergola",
         "Guides to buying a pergola in Dubai: what affects cost, louvered vs fixed, community approval (NOC), maintenance and ideas for villas.", body, schema=[crumbs_schema(trail)], prio="0.7")
    for g in GUIDES:
        path = "/guides/%s/" % g["slug"]
        t = trail + [(g["title"], path)]
        heads = re.findall(r'<h2(?: id="([^"]+)")?>(.*?)</h2>', g["body"])
        bodyhtml = g["body"]
        toc_items = []
        for i, (hid, txt) in enumerate(heads):
            if not hid:
                hid = re.sub(r"[^a-z0-9]+", "-", strip(txt).lower()).strip("-")
                bodyhtml = bodyhtml.replace("<h2>%s</h2>" % txt, '<h2 id="%s">%s</h2>' % (hid, txt), 1)
            toc_items.append('<li><a href="#%s">%s</a></li>' % (hid, strip(txt)))
        toc = '<div class="box box--light toc"><h3>On this page</h3><ol>%s</ol></div>' % "".join(toc_items)
        others = [x for x in GUIDES if x["slug"] != g["slug"]][:3]
        more = "".join('<a class="gcard" href="/guides/%s/" data-reveal><div class="reveal-img"><img src="%s" alt="%s" loading="lazy" width="900" height="600"></div><h3>%s</h3><p>%s</p></a>' % (
            o["slug"], img(o["img"]), esc(o["alt"]), esc(o["title"]), esc(o["summary"])) for o in others)
        aside = aside_box([("Louvered pergolas", "/pergolas/louvered-pergola-dubai/"), ("Fixed aluminium pergolas", "/pergolas/aluminium-pergola-dubai/"), ("Areas we serve", "/areas/")]).replace('<aside class="aside">', '<aside class="aside">' + toc)
        body = phero(t, g["h1"], g["summary"], g["img"], g["alt"], "Guide · " + datetime.date.fromisoformat(g["date"]).strftime("%d %b %Y")) + """
<section class="sec"><div class="wrap layout"><article class="prose">%s%s<p class="muted" style="margin-top:3em">Written by the Eco Pergola team, Al Quoz, Dubai. Last updated <time datetime="%s">%s</time>.</p></article>%s</div></section>
<section class="sec sec--sand"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Keep reading</span><h2>More <em>guides</em></h2></div></div><div class="glist">%s</div></div></section>%s""" % (
            bodyhtml + (faq_html(g["faqs"]) if g.get("faqs") else ""), ae_link(g["slug"], "Related reading: the"), g.get("updated", g["date"]), datetime.date.fromisoformat(g.get("updated", g["date"])).strftime("%d %B %Y"), aside, more, cta())
        art = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"], "image": img(g["img"]),
               "datePublished": g["date"], "dateModified": g.get("updated", g["date"]), "author": {"@type": "Organization", "name": "Eco Pergola", "url": BASE + "/"},
               "publisher": {"@id": BASE + "/#business"}, "mainEntityOfPage": BASE + path}
        page(path, g["title"] + " | Eco Pergola" if len(g["title"]) <= 46 else g["title"], g["desc"], body, schema=[art, crumbs_schema(t)] + ([faq_schema(g["faqs"])] if g.get("faqs") else []), image=img(g["img"]), prio="0.6", og_type="article")

def build_projects():
    trail = [("Home", "/"), ("Projects", "/projects/")]
    proj = "".join('<figure data-reveal><a href="%s/projects/%s"><div class="reveal-img"><img src="%s" alt="%s, %s project by Eco Pergola" loading="lazy" width="900" height="675"></div></a><figcaption><b><a href="%s/projects/%s">%s</a></b><span class="muted">%s · %s</span></figcaption></figure>' % (
        AE, sl, localize(u), esc(n), esc(c.lower()), AE, sl, esc(n), esc(c), esc(l)) for sl, n, c, l, u in PROJECTS)
    body = phero(trail, "Selected <em>projects</em>", "All %d projects from our main website, ecopergola.ae: pergolas, curtain walls, cladding, doors and windows, handrails and metal works for villas, towers, showrooms, restaurants and public spaces." % len(PROJECTS), "facade_banner", "", "Our work") + """
<section class="sec"><div class="wrap"><div class="pgrid">%s</div>
<p class="mt-l muted">Developers, contractors and consultants we have worked with include Emaar, Dubai Hills Estate, Samana Developers, MAG, Gargash, Dutco Construction, WSP, Khatib &amp; Alami and York Engineering Consultants. Each project links to its full page, with all photos, on our main website <a href="https://ecopergola.ae/projects">ecopergola.ae</a>.</p></div></section>%s""" % (proj, cta())
    page("/projects/", "Projects | Pergolas & Glass Works in Dubai | Eco Pergola",
         "Selected pergola, curtain wall, door and window, handrail and metal works projects by Eco Pergola in Dubai Hills, Sharjah and across the UAE.", body, schema=[crumbs_schema(trail)], prio="0.7")

def build_about():
    trail = [("Home", "/"), ("About", "/about/")]
    body = phero(trail, "A Dubai workshop<br>that <em>builds</em> what it draws", "Eco Pergola Technical Services LLC designs, fabricates and installs pergolas, aluminium and glass works from Al Quoz Industrial Area 3.", "villa_glass", "", "About us") + """
<section class="sec"><div class="wrap split-2"><div><h2 class="eyebrow">Who we are</h2><p class="statement">More than ten years in UAE construction, more than a hundred clients, and one simple rule: the team that measures your site is the team that builds for it.</p></div>
<div class="prose" data-reveal><p>Eco Pergola is a Dubai aluminium and glass contractor. Alongside pergolas we deliver curtain walls, aluminium doors and windows, architectural metal works, skylights and domes, cladding, handrails, glass partitions, louvers and shower enclosures: ten specialist services under one roof.</p>
<p>Our workshop and showroom are in Al Quoz Industrial Area 3, where profiles are cut, assembled and finished before they go to site. Our in-house crew installs them, following ISO 45001 safety procedures, and every facade job is checked for water and air tightness before handover.</p>
<h3>Certifications</h3><ul><li>ISO 9001:2015 (quality management)</li><li>ISO 14001:2015 (environmental management)</li><li>ISO 45001:2018 (occupational health and safety)</li></ul><p class="muted">Certified by QAI Certification Services.</p>
<h3>Systems we work with</h3><p>Schüco, Gutmann, Alumil, EFP by Kömmerling and Altest.</p>
<h3>Our other sites</h3><p>You may also know us from <a href="https://ecopergola.ae/" rel="noopener">ecopergola.ae</a> and our sister brand <a href="https://www.ecosmartline.com/" rel="noopener">Eco Smart Line</a>, which focuses on facades, minimalist doors and glass rooms.</p></div></div></section>
%s
<section class="sec sec--tight"><div class="wrap"><div class="trust" data-reveal><div><b data-count="10" data-suffix="+">10+</b><span>years in UAE construction</span></div><div><b data-count="100" data-suffix="+">100+</b><span>clients served</span></div><div><b data-count="10">10</b><span>specialist services</span></div><div><b data-count="3">3</b><span>ISO certifications</span></div></div></div></section>
%s""" % (process_html(), cta())
    page("/about/", "About Eco Pergola | Aluminium & Glass Contractor, Dubai",
         "Eco Pergola Technical Services LLC: 10+ years in UAE construction, own workshop in Al Quoz, ISO 9001, 14001 and 45001 certified. Pergolas, aluminium and glass.", body,
         schema=[crumbs_schema(trail)], prio="0.6")

def contact_form(compact=False):
    opts = "".join("<option>%s</option>" % esc(p["short"]) for p in PERGOLAS) + "".join("<option>%s</option>" % esc(s["short"]) for s in SERVICES) + "<option>Repair or service</option><option>Something else</option>"
    areas = "".join("<option>%s</option>" % esc(a) for a in AREAS_ALL) + "<option>Other area in Dubai</option><option>Elsewhere in the UAE</option>"
    return """<form class="form" action="/send.php" method="post" data-ajax>
<div class="field"><label for="f-name">Name</label><input id="f-name" name="name" required autocomplete="name" maxlength="80"></div>
<div class="field"><label for="f-phone">Phone / WhatsApp</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" maxlength="30" placeholder="+971"></div>
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" maxlength="120"></div>
<div class="field"><label for="f-area">Area</label><select id="f-area" name="area"><option value="">Select…</option>%s</select></div>
<div class="field full"><label for="f-service">I'm interested in</label><select id="f-service" name="service"><option value="">Select…</option>%s</select></div>
<div class="field full"><label for="f-msg">Tell us about the space</label><textarea id="f-msg" name="message" maxlength="3000" placeholder="Rough size, where it goes, anything you have in mind"></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
<input type="hidden" name="ts" value=""><input type="hidden" name="page" value="">
<div class="full"><button class="btn" type="submit">Send enquiry %s</button></div>
<p class="form-status" role="status" aria-live="polite"></p>
<p class="full muted" style="font-size:13.5px;margin:0">We use your details only to reply to this enquiry. See our <a href="/privacy-policy/">privacy policy</a>.</p>
</form>""" % (areas, opts, SVG["arrow"])

def build_contact():
    trail = [("Home", "/"), ("Contact", "/contact/")]
    body = """<section class="sec" style="padding-top:150px"><div class="wrap">%s<div class="contact-grid">
<div><span class="eyebrow">Contact</span><h1 data-lines style="font-size:clamp(44px,6vw,86px)">Book a free<br><em>site visit</em></h1>
<p class="lead" data-reveal>Tell us a little about the space. We usually reply the same working day. For the quickest answer, send photos on WhatsApp.</p>
<ul class="contact-lines">
<li><small>Call &amp; WhatsApp</small><a href="tel:%s">%s</a></li>
<li><small>Email</small><a href="mailto:%s">%s</a></li>
<li><small>Workshop &amp; showroom</small><span>%s, Dubai, UAE · P.O. Box %s</span></li>
<li><small>Hours</small><span>%s</span></li></ul>
<a class="btn btn--wa" href="%s?text=%s" rel="noopener">%s Message on WhatsApp</a></div>
<div data-reveal>%s</div></div>
<iframe class="map mt-l" title="Map: Al Quoz Industrial Area 3, Dubai" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Al+Quoz+Industrial+Area+3,+Dubai&amp;output=embed"></iframe>
</div></section>""" % (crumbs_html(trail), SITE["phone"], SITE["phone_display"], SITE["email"], SITE["email"], SITE["street"], SITE["pobox"], SITE["hours"],
                         SITE["wa"], "Hello%20Eco%20Pergola%2C%20I%27d%20like%20a%20quote%20for%20a%20pergola.", SVG["wa"], contact_form())
    cp = {"@context": "https://schema.org", "@type": "ContactPage", "url": BASE + "/contact/", "about": {"@id": BASE + "/#business"}}
    page("/contact/", "Contact Eco Pergola | Free Site Visit | +971 55 339 9107",
         "Book a free pergola site visit in Dubai. Call or WhatsApp +971 55 339 9107, email info@ecopergola.ae, or visit our workshop in Al Quoz Industrial Area 3.", body,
         schema=[cp, crumbs_schema(trail)], light=True, prio="0.8")

def build_misc():
    body = """<section class="sec" style="padding-top:160px"><div class="wrap prose"><span class="eyebrow">Thank you</span><h1>We've got your <em>message</em></h1>
<p class="lead">Our team will get back to you shortly, usually the same working day. If it's urgent, call or WhatsApp <a href="tel:%s">%s</a>.</p><a class="btn" href="/">Back to home %s</a></div></section>""" % (SITE["phone"], SITE["phone_display"], SVG["arrow"])
    page("/thank-you/", "Thank you | Eco Pergola", "Thanks for contacting Eco Pergola.", body, light=True, noindex=True)
    body = """<section class="sec" style="padding-top:160px"><div class="wrap prose"><span class="eyebrow">Privacy</span><h1>Privacy <em>policy</em></h1>
<p>This website is operated by %s, %s, Dubai, UAE.</p>
<h2>What we collect</h2><p>When you send an enquiry we receive the details you enter (name, phone, email, area, service and message) and the page you sent it from. We use them only to reply to you and prepare a quotation.</p>
<h2>How we keep it</h2><p>Enquiries are delivered to our company email. We do not sell or share your details with third parties for marketing.</p>
<h2>Cookies and analytics</h2><p>The site may use privacy-respecting analytics to understand which pages are useful. Embedded Google Maps and fonts are loaded from Google.</p>
<h2>Your choices</h2><p>To see, correct or delete the details you sent us, email <a href="mailto:%s">%s</a>.</p>
<p class="muted">Last updated 7 December 2026.</p></div></section>""" % (SITE["legal"], SITE["street"], SITE["email"], SITE["email"])
    page("/privacy-policy/", "Privacy Policy | Eco Pergola", "How Eco Pergola Technical Services LLC handles the details you send through this website.", body, light=True, prio="0.2")
    body = """<section class="sec" style="padding-top:160px;min-height:70vh"><div class="wrap"><span class="eyebrow">404</span><h1>This page has <em>moved</em> or never existed</h1>
<p class="lead">Try the <a href="/pergolas/">pergolas</a>, <a href="/services/">services</a> or <a href="/contact/">contact</a> pages, or go <a href="/">home</a>.</p></div></section>"""
    page("/404.html", "Page not found | Eco Pergola", "Page not found.", body, light=True, noindex=True)

def build_static():
    # assets
    dst = os.path.join(OUT, "assets")
    shutil.copytree(os.path.join(SRC, "assets"), dst, dirs_exist_ok=True)
    # root static files (.htaccess, send.php, favicon...)
    for f in os.listdir(os.path.join(SRC, "static")):
        shutil.copy(os.path.join(SRC, "static", f), os.path.join(OUT, f))
    # sitemap
    # lastmod changes only when a page's HTML changes (stored in src/lastmod.json), so search engines can trust it
    old = json.load(open(LASTMOD_FILE)) if os.path.exists(LASTMOD_FILE) else {}
    new = {p: (old[p] if p in old and old[p][0] == HASHES[p] else [HASHES[p], TODAY]) for p, _ in SITEMAP}
    with open(LASTMOD_FILE, "w") as fh:
        json.dump(new, fh, indent=1, sort_keys=True)
    urls = "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n" % (BASE, p, new[p][1], pr) for p, pr in SITEMAP)
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    write("/robots.txt", "User-agent: *\nAllow: /\nDisallow: /send.php\nDisallow: /thank-you/\n\nSitemap: %s/sitemap.xml\n" % BASE)
    write("/site.webmanifest", json.dumps({"name": "Eco Pergola", "short_name": "Eco Pergola", "start_url": "/", "display": "standalone",
                                           "background_color": "#f4f0e8", "theme_color": "#12171a",
                                           "icons": [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}, indent=1))
    write("/assets/remote-images.json", json.dumps(REMOTE, indent=1, sort_keys=True))
    if GSC_TOKEN.startswith("google") and GSC_TOKEN.endswith(".html"):
        write("/" + GSC_TOKEN, "google-site-verification: %s" % GSC_TOKEN)

def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    build_home()
    build_hub("pergolas", "Pergolas", PERGOLAS, "Aluminium pergolas,<br>made in <em>Dubai</em>",
              "Louvered, motorised, glass roof, fixed, car parking and commercial pergolas. Designed for UAE heat, wind and sand, fabricated in Al Quoz and installed by our own crew.",
              "pergola", "Pergolas Dubai | Louvered, Motorised, Glass & Fixed",
              "Every type of aluminium pergola for Dubai villas, roofs, driveways and restaurants: louvered, motorised, glass roof, fixed and carport. Free site visit.",
              "Not sure which one? Most villa terraces suit a louvered roof; car parks and side yards suit a fixed one. We will advise at the site visit.")
    build_hub("services", "Services", SERVICES, "Aluminium and<br>glass <em>works</em>",
              "Beyond pergolas, our Al Quoz workshop delivers curtain walls, doors and windows, handrails, skylights, partitions, louvers, cladding, metal works and shower enclosures.",
              "facade_banner", "Aluminium & Glass Services Dubai | Eco Pergola",
              "Curtain walls, aluminium doors and windows, glass handrails, skylights, partitions, louvers, cladding, metal works and shower enclosures in Dubai.",
              "Ten specialist services under one roof, so the pergola, doors, balustrades and glazing match.")
    for p in PERGOLAS:
        build_detail(p, "pergolas", "Pergolas")
    for s in SERVICES:
        build_detail(s, "services", "Services")
    build_areas()
    build_guides()
    build_projects()
    build_about()
    build_contact()
    build_misc()
    build_static()
    print("Built %d indexable pages into %s" % (len(SITEMAP), OUT))

if __name__ == "__main__":
    main()
