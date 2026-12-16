# -*- coding: utf-8 -*-
"""Site content for ecopergola.us.

All facts here come from the company's own sites (ecopergola.ae, ecosmartline.com).
Do not add testimonials, reviews, ratings, prices or certifications that the
company has not confirmed.
"""

SITE = {
    "name": "Eco Pergola",
    "legal": "Eco Pergola Technical Services LLC",
    "url": "https://ecopergola.us",
    "phone": "+971553399107",
    "phone_display": "+971 55 339 9107",
    "wa": "https://wa.me/971553399107",
    "email": "info@ecopergola.ae",
    "street": "Al Quoz Industrial Area 3",
    "city": "Dubai",
    "country": "AE",
    "pobox": "390774",
    "geo": (25.1306, 55.2420),
    "hours": "Mon to Sat, 8:00 AM to 6:00 PM",
    "sister": [
        ("Eco Pergola UAE", "https://ecopergola.ae/"),
        ("Eco Smart Line", "https://www.ecosmartline.com/"),
    ],
}

ECO = "https://ecopergola.ae/uploads/"
def U(pid, w=1600):
    return "https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=%d&q=70" % (pid, w)

IMG = {
    # The company's own photos (hosted on ecopergola.ae)
    "pergola": ECO + "services/pergolas-5b04f3.webp",
    "louvered": ECO + "services/louvered-pergolas-54bd51.webp",
    "motorized": ECO + "services/motorized-pergolas-b1092d-sm.webp",
    "fixed": ECO + "services/fixed-roof-aluminium-pergolas-65215b-sm.webp",
    "glassroof": ECO + "services/glass-roof-pergolas-bf4317-sm.webp",
    "carpark": ECO + "services/car-parking-pergolas-c65755-sm.webp",
    "commercial": ECO + "services/restaurant-and-commercial-pergolas-c4ca14.webp",
    "waterfront": ECO + "site/banner-projects-projects-page-7e7acf.webp",
    "facade_banner": ECO + "site/banner-services-services-page-cf1d59.webp",
    "curtain": ECO + "services/curtain-walls-8af3c9-sm.webp",
    "doors": ECO + "services/doors-and-windows-7b7128-sm.webp",
    "metal": ECO + "services/architectural-metal-works-724b33-sm.webp",
    "skylight": ECO + "services/skylights-domes-751f26-sm.webp",
    "cladding": ECO + "services/cladding-works-fb684e-sm.webp",
    "handrail": ECO + "services/handrails-e01879-sm.webp",
    "partition": ECO + "services/glass-partitions-755054-sm.webp",
    "louvers": ECO + "services/louvers-a27357-sm.webp",
    "shower": ECO + "services/shower-enclosures-ae4fb0-sm.webp",
    # Licensed stock (Unsplash License) for lifestyle and context
    "villa_pool": U("1613977257363-707ba9348227"),
    "villa_pool2": U("1613977257592-4871e5fcd7c4"),
    "villa_white": U("1613490493576-7fde63acd811"),
    "villa_glass": U("1582268611958-ebfd161ef9cf"),
    "villa_dusk": U("1512917774080-9991f1c4c750"),
    "villa_sky": U("1600596542815-ffad4c1539a9"),
    "patio_pool": U("1766603636766-1f4662469448"),
    "patio_couch": U("1696846912973-3233cc80bf86"),
    "family_cafe": U("1788946858958-949e1ffa13d4"),
    "child_patio": U("1785451154851-f452227a4cf7"),
    "pool_table": U("1692736933760-8a8a9b8c1b6f"),
    "golden_pool": U("1544984243-ec57ea16fe25"),
}

PROJECTS = [
    # (slug on ecopergola.ae/projects/, name, service, place, photo path) - same list as ecopergola.ae
    ('neem-lounge-restaurant-cafe', 'Neem Lounge Restaurant & Cafe', 'Pergolas', 'Restaurant', ECO + "projects/24/neem-lounge-restaurant-cafe-dadb4c-sm.webp"),
    ('jayadeep-villa', 'Jaydeep Villa', 'Doors and windows', 'Dubai Hills', ECO + "projects/4/jaydeep-villa-8b9302-sm.webp"),
    ('fairyway-villa-b4-dubai-hills', 'Fairway Villa B4', 'Curtain walls', 'Dubai Hills', ECO + "projects/18/fairyway-villa-b4-dubai-hills-b1b350-sm.webp"),
    ('address-hillcrest-dubai-hills', 'Address Hillcrest', 'Handrails', 'Dubai Hills', ECO + "projects/15/address-hillcrest-dubai-hills-7753fe-sm.webp"),
    ('armani-dubai-mall', 'Armani, Dubai Mall', 'Cladding works', 'Dubai Mall', ECO + "projects/14/armani-dubai-mall-558c2a-sm.webp"),
    ('mercedes-benz-showroom', 'Mercedes-Benz Showroom', 'Cladding works', 'Showroom', ECO + "projects/13/mercedes-benz-showroom-98f2af-sm.webp"),
    ('facade-at-voyah-motors-showroom', 'Voyah Motors Showroom Facade', 'Curtain walls', 'Showroom', ECO + "projects/12/facade-at-voyah-motors-showroom-e4dbb6-sm.webp"),
    ('multibrand-car-showroom', 'Multibrand Car Showroom', 'Curtain walls', 'Showroom', ECO + "projects/11/multibrand-car-showroom-9e7383-sm.webp"),
    ('samana-avenue-proposed-residential-building-2b-g-16', 'Samana Avenue Residential Building (2B+G+16)', 'Cladding works', 'Residential tower', ECO + "projects/7/samana-avenue-proposed-residential-building-2b-g-16-c19d1a-sm.webp"),
    ('45-villas-at-muhammad-bin-rashid-al-maktoum-city-district-1', '45 Villas, MBR City District One', 'Doors and windows', 'MBR City', ECO + "projects/10/45-villas-at-muhammad-bin-rashid-al-maktoum-city-district-1-989256-sm.webp"),
    ('504-villas-in-garden-city', '504 Villas in Garden City', 'Doors and windows', 'Garden City', ECO + "projects/8/504-villas-in-garden-city-418827-sm.webp"),
    ('29-building-polo-residences', '29 Buildings, Polo Residences', 'Handrails', 'Polo Residences', ECO + "projects/9/29-building-polo-residences-3c54b3-sm.webp"),
    ('polo-town-houses', 'Polo Town Houses', 'Handrails', 'Polo Residences', ECO + "projects/5/polo-town-houses-826da2-sm.webp"),
    ('c038-residential-building', 'C038 Residential Building', 'Curtain walls', 'Residential building', ECO + "projects/25/c038-residential-building-7130bd-sm.webp"),
    ('emerald-hills-villa', 'Emerald Hills Villa', 'Handrails', 'Villa', ECO + "projects/26/emerald-hills-villa-120691-sm.webp"),
    ('private-villa', 'Private Villa', 'Architectural metal works', 'Villa', ECO + "projects/19/private-villa-b697bb-sm.webp"),
    ('private-villa-2', 'Private Villa 2', 'Curtain walls', 'Villa', ECO + "projects/20/private-villa-438eb6-sm.webp"),
    ('private-villa-3', 'Private Villa 3', 'Doors and windows', 'Villa', ECO + "projects/21/private-villa-4575d3-sm.webp"),
    ('private-villa-4', 'Private Villa 4', 'Curtain walls', 'Villa', ECO + "projects/23/private-villa-32fbc7-sm.webp"),
    ('sharjah-national-park', 'Sharjah National Park', 'Handrails', 'Sharjah', ECO + "projects/16/sharjah-national-park-a74e78-sm.webp"),
    ('art-living-center', 'Art Living Center', 'Handrails', 'Commercial', ECO + "projects/17/art-living-center-bc37a0-sm.webp"),
]

PROCESS = [
    ("Free site visit", "We come to the villa, roof or restaurant, measure, check the slab and fixing points, and talk through how you want to use the space."),
    ("Drawings and written quote", "You get an itemised quotation with a drawing, so you can compare options such as louvered against fixed or glass roofs."),
    ("Community approval", "Many Dubai communities need a no-objection letter before outdoor structures go up. We prepare the drawings for your submission."),
    ("Fabrication in Al Quoz", "Profiles are cut, assembled and powder coated in our own workshop in Al Quoz Industrial Area 3, then labelled for site."),
    ("Installation by our own crew", "Our installers fit the structure, anchors, gutters, motors and lighting. A typical villa pergola goes up in two to four days."),
    ("Handover and aftercare", "We show you the controls and cleaning routine, and we service motors, seals, gutters and lighting afterwards."),
]

AREAS_ALL = ["Palm Jumeirah", "Dubai Hills Estate", "Arabian Ranches", "Emirates Hills", "Jumeirah", "Al Barsha",
             "Business Bay", "Dubai Marina", "Jumeirah Golf Estates", "Tilal Al Ghaf", "Mudon", "DAMAC Hills",
             "Al Furjan", "The Springs & Meadows", "Jumeirah Village", "Downtown Dubai"]

GENERAL_FAQ = [
    ("Is a pergola waterproof?", "It depends on the roof. A glass or solid roof keeps rain out. A louvered roof, when closed, sends normal rain into gutters hidden in the beams and posts. A slatted roof gives shade only. The sides stay open unless you add zip screens or glass."),
    ("How much does a pergola cost in Dubai?", "Price depends on the covered area, the roof type, how many motors and modules are needed, the span between posts, the finish and extras such as LED lighting, heaters or side screens. We give a written, itemised quote after a free site visit. If you send photos and rough sizes on WhatsApp we can give an early budget range."),
    ("Do I need permission to build a pergola?", "Many Dubai communities and master developers ask for a no-objection letter before an outdoor structure is installed. We prepare the drawings you need for that submission."),
    ("How long does it take?", "Measuring, drawings and fabrication usually take a few weeks after drawings are approved. Installation of a typical villa pergola on site takes two to four days. Your quotation confirms the timeline."),
]

# ---------------------------------------------------------------------------
# Pergola product pages
# ---------------------------------------------------------------------------
PERGOLAS = [
  {
    "slug": "louvered-pergola-dubai",
    "short": "Louvered pergolas",
    "title": "Louvered Pergola Dubai | Bioclimatic Aluminium Pergolas",
    "desc": "Bioclimatic louvered aluminium pergolas made in Al Quoz and installed across Dubai. Blades rotate to about 135°, hidden gutters, rain sensors. Free site visit.",
    "h1": "Louvered pergolas<br>that follow the <em>sun</em>",
    "lead": "A roof of aluminium blades that you turn open for air and winter sun, or close for full shade and shelter from light rain. Made in our Al Quoz workshop and fitted by our own crew.",
    "img": "louvered", "alt": "Louvered aluminium pergola with LED lighting over a waterfront terrace in Dubai",
    "card": "Rotating aluminium blades for shade, airflow and rain cover.",
    "body": """
<h2>Why louvered roofs suit Dubai</h2>
<p>Most of the year a Dubai terrace needs two different things at different times of day. At midday you want deep shade. In the evening and through the cooler months you want air moving and some sky overhead. A fixed roof can only do one of those. A louvered, or bioclimatic, pergola does both, because the roof blades rotate together from fully closed to about 135 degrees.</p>
<p>When the blades are partly open, hot air rises out through the roof instead of collecting underneath, so the space feels cooler than under a solid cover. When they are closed, they overlap and send rain into channels on each blade and then into gutters hidden inside the beams and posts.</p>

<h2>What is included</h2>
<ul>
<li>Extruded aluminium blades between two structural beams, with stainless steel fixings</li>
<li>Blade rotation from closed to about 135 degrees</li>
<li>Integrated gutters and downpipes concealed in the frame</li>
<li>Powder coating in any RAL colour, or a wood-effect finish, chosen for strong UV resistance</li>
<li>Posts anchored to your slab or to new footings sized for the structure and local wind</li>
</ul>

<h2>Wall-mounted or freestanding</h2>
<p>A wall-mounted louvered pergola fixes to the villa on one side and stands on two or more posts on the other. It works well over a living-room terrace or kitchen door. A freestanding pergola stands on four or more posts and can go anywhere in the garden, beside a pool or on a roof terrace. Large areas are built as several modules side by side, each with its own motor, so you can open one zone and keep another shaded.</p>

<h2>Options you can add now or later</h2>
<ul class="chips"><li>Motor with remote or wall switch</li><li>App control</li><li>Rain sensor</li><li>Wind sensor</li><li>LED strip lighting</li><li>Infrared heaters</li><li>Ceiling fans</li><li>Misting system</li><li>Vertical zip screens</li><li>Sliding or guillotine glass sides</li></ul>
<p>Zip screens give shade, privacy and insect protection on the sides. Sliding or guillotine glass turns the pergola into an all-weather room. Because the frame is designed for them, these extras can be added later without changing the structure.</p>

<h2>Built for heat, wind and sand</h2>
<p>Aluminium does not rust or rot and does not need repainting. We size posts and anchors for wind at your location, which matters on rooftops and open plots. A wind sensor can open the blades automatically in strong gusts, and the blades and gutters are easy to rinse clean after a dusty day.</p>
<div class="note">Not sure between louvered and fixed? A fixed slatted roof costs less and has no moving parts, which suits car parks or side yards. See our <a href="/guides/louvered-vs-fixed-pergola/">louvered vs fixed pergola guide</a>.</div>
""",
    "faqs": [
      ("Does a louvered pergola keep the rain out?", "With the blades closed, rain runs into the channels on each blade and drains through gutters hidden in the beams and posts, so the area under the roof stays dry in normal rain. The sides stay open unless you add screens or glass."),
      ("Can it handle Dubai wind and sand?", "Yes, when it is sized and anchored correctly for the site. We calculate the posts and anchors for local wind loads, and an optional wind sensor opens the blades in strong wind. Rinsing the blades and gutters keeps sand from building up."),
      ("Manual or motorised?", "Small pergolas can use a manual crank. Most clients choose a motor, controlled by a remote, a wall switch or an app, and add a rain sensor that closes the roof automatically."),
      ("What colours are available?", "Any RAL powder-coat colour, plus wood-effect finishes. Many clients match the pergola to their existing window and door frames."),
    ] + GENERAL_FAQ[1:3],
    "related": ["motorized-pergola-dubai", "glass-roof-pergola-dubai", "aluminium-pergola-dubai"],
  },
  {
    "slug": "motorized-pergola-dubai",
    "short": "Motorised pergolas",
    "title": "Motorized Pergola Dubai | Remote & App Controlled Louvres",
    "desc": "Motorised louvered pergolas in Dubai with remote, wall switch or app control, rain and wind sensors, LED lighting and zip screens. Made and fitted by our team.",
    "h1": "Motorised pergolas,<br>one <em>tap</em> from shade",
    "lead": "Open the roof for a breeze, close it when the sun climbs or a shower rolls in. A quiet motor turns every blade together, from a remote, a wall switch or your phone.",
    "img": "motorized", "alt": "Motorised louvered aluminium pergola over a villa patio",
    "card": "Remote, wall-switch or app control with rain and wind sensors.",
    "body": """
<h2>How a motorised pergola works</h2>
<p>A motorised pergola is a louvered pergola with an electric actuator hidden in the frame. The motor turns all the blades in a module at once, so you can set the roof anywhere from closed to fully open. Bigger roofs are split into modules, each with its own motor, which lets you shade the dining table while leaving the pool edge open.</p>
<h2>Ways to control it</h2>
<ul>
<li><strong>Remote control</strong> for everyday use from the sofa or the pool</li>
<li><strong>Wall switch</strong> beside the terrace door</li>
<li><strong>App control</strong> if you want to open or close the roof from anywhere</li>
</ul>
<h2>Sensors that look after the roof</h2>
<p>A <strong>rain sensor</strong> closes the blades as soon as rain starts, so cushions stay dry while you are out. A <strong>wind sensor</strong> can open the blades in strong wind to reduce load on the structure. Both are optional and can be added later.</p>
<h2>Lighting, heating and comfort</h2>
<p>Because power is already running to the motor, motorised pergolas are a natural place for LED strip lighting along the beams, infrared heaters for winter nights, ceiling fans or a misting line for summer evenings. Cables run inside the profiles so nothing hangs loose.</p>
<ul class="chips"><li>LED strips</li><li>Infrared heaters</li><li>Ceiling fans</li><li>Misting</li><li>Zip screens</li><li>Sliding glass</li><li>Guillotine glass</li></ul>
<h2>Is a motor worth it?</h2>
<p>For a small pergola that you adjust once a day, a manual crank works. Most villa owners still choose a motor, because the roof gets used far more when changing it takes a second. If you are unsure, ask us to quote both so you can compare.</p>
""",
    "faqs": [
      ("Can I add a motor to a manual pergola later?", "It depends on the system. Some manual louvered roofs can be upgraded, others need new parts. Send us photos of your pergola on WhatsApp and we will tell you what is possible."),
      ("What happens if the power goes off?", "The blades stay in whatever position they were in. Once power returns, the controls work as normal."),
      ("Do you repair motors on existing pergolas?", "Yes. We service louvre motors, seals, gutters and lighting, including on pergolas installed by other companies."),
    ] + GENERAL_FAQ[1:2],
    "related": ["louvered-pergola-dubai", "commercial-pergola-dubai", "glass-roof-pergola-dubai"],
  },
  {
    "slug": "aluminium-pergola-dubai",
    "short": "Fixed-roof aluminium pergolas",
    "title": "Aluminium Pergola Dubai | Fixed Roof & Slatted Pergolas",
    "desc": "Fixed-roof and slatted aluminium pergolas for Dubai villas, gardens and roof terraces. Powder-coated or wood-effect, no rot, no repainting. Free site visit.",
    "h1": "Fixed aluminium pergolas,<br><em>simple</em> and lasting",
    "lead": "Slatted or solid aluminium roofs with no moving parts. A sensible choice when you want reliable shade over a garden seat, side yard or roof terrace for the long run.",
    "img": "fixed", "alt": "Grey aluminium pergola over a villa garden seating area",
    "card": "Slatted or solid roofs with no moving parts.",
    "body": """
<h2>Two kinds of fixed roof</h2>
<p><strong>Slatted roofs</strong> use aluminium slats set at a fixed spacing and angle. They cut glare and heat but let air through, and they give shade rather than rain cover. <strong>Solid roofs</strong> use insulated or flat aluminium panels with a slight fall to a gutter, so they keep rain off as well as sun.</p>
<h2>Why aluminium instead of timber</h2>
<p>Timber pergolas look warm on day one, then crack, warp and fade in UAE sun. Powder-coated aluminium will not rot, warp or need repainting. If you like the look of wood, we can finish the profiles in a wood-effect coating that keeps its colour.</p>
<h2>Where fixed pergolas work best</h2>
<ul>
<li>Garden seating and outdoor kitchens that need all-day shade</li>
<li>Roof terraces in apartment buildings and townhouses</li>
<li>Side yards and walkways between the villa and the boundary wall</li>
<li>Car parking, where a simple slatted or solid roof is enough</li>
</ul>
<h2>Details that make a difference</h2>
<p>We hide gutters in the frame, use stainless steel fixings, and match colour and line to your existing doors and windows so the pergola looks like part of the house. LED strips, fans and side screens can be fitted to a fixed pergola just as they can to a louvered one.</p>
<div class="note">If you want the option to open the roof in winter, compare this with a <a href="/pergolas/louvered-pergola-dubai/">louvered pergola</a>.</div>
""",
    "faqs": [
      ("Is a fixed aluminium pergola cheaper than a louvered one?", "Usually yes, because it has no blades to rotate and no motor. It is a good choice where you only need fixed shade."),
      ("Can a fixed pergola keep out rain?", "A solid panel roof with a gutter keeps out rain. A slatted roof gives shade and airflow but lets rain through."),
      ("Will it fade?", "We use powder coatings selected for strong UV resistance, in any RAL colour or a wood effect."),
    ] + GENERAL_FAQ[2:4],
    "related": ["louvered-pergola-dubai", "car-parking-pergola-dubai", "glass-roof-pergola-dubai"],
  },
  {
    "slug": "glass-roof-pergola-dubai",
    "short": "Glass roof pergolas",
    "title": "Glass Roof Pergola Dubai | Laminated & Tinted Glass Canopies",
    "desc": "Glass roof pergolas in Dubai: laminated or tinted glass on slim aluminium frames. Keep the light, keep out dust and rain. Free site visit and written quote.",
    "h1": "Glass roof pergolas,<br>light <em>without</em> the dust",
    "lead": "Laminated or tinted glass on a slim aluminium frame. You keep the daylight and the view of the sky, and the space below stays clear of rain and blown sand.",
    "img": "glassroof", "alt": "Glass roof with an aluminium grid frame letting daylight in",
    "card": "Laminated or tinted glass on a slim aluminium frame.",
    "body": """
<h2>When a glass roof is the right choice</h2>
<p>Glass roofs suit spaces where daylight matters as much as shelter: a breakfast area next to the kitchen, a link between two parts of the villa, or a terrace that would otherwise darken the rooms behind it. They also suit spaces that you want to keep clean, because dust and leaves land on the glass rather than on your furniture.</p>
<h2>Glass and frame</h2>
<ul>
<li>Laminated safety glass, so the panes hold together if broken</li>
<li>Tinted or solar-control options to reduce heat and glare</li>
<li>Slim powder-coated aluminium framing with concealed drainage</li>
<li>Roof fall designed so water runs to a hidden gutter</li>
</ul>
<h2>Managing heat under glass</h2>
<p>Clear glass in full Dubai sun can get hot underneath. We usually combine glass roofs with tinted or solar-control glass, external or internal shading, ceiling fans or open sides. If you need adjustable shade, a <a href="/pergolas/louvered-pergola-dubai/">louvered roof</a> or a mix of the two may work better. We will talk you through it at the site visit.</p>
<h2>Turning it into a glass room</h2>
<p>Add sliding or guillotine glass between the posts and a glass roof pergola becomes a sun room you can use through the winter months. Our sister company <a href="https://www.ecosmartline.com/glass-rooms-dubai" rel="noopener">Eco Smart Line</a> also builds full glass rooms.</p>
""",
    "faqs": [
      ("Does a glass roof make the space too hot?", "Clear glass can. We recommend tinted or solar-control glass and good airflow, and we can add fans or shading. A louvered roof is the better choice if you need full shade at midday."),
      ("How do I clean a glass roof?", "Rinse it with water and a soft brush or squeegee. Rain helps, and the slope sends water and dirt to the gutter."),
      ("Is the glass safe?", "We use laminated glass for roofs, so if a pane is broken the pieces stay bonded to the interlayer."),
    ] + GENERAL_FAQ[1:3],
    "related": ["louvered-pergola-dubai", "aluminium-pergola-dubai", "commercial-pergola-dubai"],
  },
  {
    "slug": "car-parking-pergola-dubai",
    "short": "Car parking pergolas",
    "title": "Car Parking Shade Dubai | Aluminium Carport Pergolas",
    "desc": "Aluminium car parking shades and carport pergolas for Dubai villas and buildings: slatted, solid or glass roofs sized for wind. Free site visit and quote.",
    "h1": "Car parking pergolas<br>that <em>match</em> the house",
    "lead": "A cleaner, longer-lasting alternative to fabric car shades. Aluminium slatted or solid roofs, sized for wind and finished to match your villa.",
    "img": "carpark", "alt": "Aluminium canopy at a building entrance in Dubai",
    "card": "Aluminium carports sized for wind, finished to match.",
    "body": """
<h2>Shade for the car, not a tent in the driveway</h2>
<p>Fabric car shades are cheap and quick, but they fade, sag and tear in UAE sun and wind. An aluminium car parking pergola is a permanent structure designed around your driveway, with the same colour and lines as your gate, windows and doors.</p>
<h2>Roof options</h2>
<ul>
<li><strong>Slatted aluminium</strong> for shade and airflow</li>
<li><strong>Solid aluminium panels</strong> to keep off rain, bird droppings and falling leaves</li>
<li><strong>Glass</strong> where light into the house matters</li>
</ul>
<h2>Structure and approvals</h2>
<p>Driveway pergolas often need long spans so you can open doors and turn easily. We size posts and beams for that span and for local wind, and anchor them into the slab or new footings. Car parking structures are visible from the street, so community approval is common. We prepare the drawings for your submission.</p>
<h2>Aluminium or fabric: an honest comparison</h2>
<p>Fabric shades (PVC or HDPE membranes on steel frames) are the usual low-cost option, and for a rented villa or a temporary car park they can make sense. For a home you plan to stay in, the differences add up over the years:</p>
<ul>
<li><strong>Lifespan in UAE sun.</strong> Fabric fades and loses tension and usually needs replacing after a few summers. Powder-coated aluminium keeps its shape and colour and does not need repainting.</li>
<li><strong>Wind.</strong> A loose membrane flaps and pulls on its fixings in a shamal. An aluminium roof is a rigid structure, with posts and anchors sized for wind at your site.</li>
<li><strong>Rain and mess.</strong> Most fabric lets some water through and collects sand in the sag. A solid aluminium roof sends rain to a hidden gutter, and slats or panels rinse clean.</li>
<li><strong>Looks.</strong> A driveway shade is the first thing visitors see. Aluminium can match the colour of your gate, windows and <a href="/pergolas/aluminium-pergola-dubai/">garden pergola</a>, so the front of the villa looks finished.</li>
</ul>
<p>Aluminium costs more on day one. What a car parking pergola costs depends on the span, the roof type and the finish; our <a href="/guides/pergola-cost-dubai/">pergola cost guide</a> explains each factor.</p>
<h2>Useful extras</h2>
<ul class="chips"><li>LED downlights</li><li>Hidden gutters and downpipes</li><li>Wood-effect finish</li><li>Side screens</li><li>Multiple bays</li></ul>
""",
    "faqs": [
      ("Is an aluminium car shade better than a fabric one?", "For a home you will stay in, usually yes. Aluminium does not fade, sag or tear, copes better with wind and can keep off rain with a solid roof. Fabric is cheaper at the start and can suit a short-term or temporary need."),
      ("Do I need community approval for a car parking shade?", "Often yes, because a driveway structure is visible from the street. Rules vary by community; our pergola approval guide explains the usual steps, and we prepare the drawings for your submission."),
      ("How many cars can one pergola cover?", "As many as your plot allows. We design single, double and multi-bay structures, keeping posts out of the way of doors and turning space."),
      ("Can you build car parking pergolas for buildings and offices?", "Yes. We also build canopies and shade structures for commercial and residential buildings."),
    ] + GENERAL_FAQ[1:4],
    "related": ["aluminium-pergola-dubai", "commercial-pergola-dubai", "louvered-pergola-dubai"],
  },
  {
    "slug": "commercial-pergola-dubai",
    "short": "Restaurant & commercial pergolas",
    "title": "Restaurant & Commercial Pergola Dubai | Outdoor Seating",
    "desc": "Louvered and fixed aluminium pergolas for Dubai restaurants, cafes, hotels and offices. Extend seating all year with lighting, heaters, fans and screens.",
    "h1": "Pergolas for restaurants,<br>cafes and <em>terraces</em>",
    "lead": "Outdoor covers that let you seat guests for more of the year. Louvered or fixed aluminium roofs with lighting, heaters, fans and side screens, built by a team that also fabricates in Dubai.",
    "img": "commercial", "alt": "Outdoor terrace seating with glass balustrade overlooking the Dubai skyline",
    "card": "Outdoor seating covers for restaurants, cafes and offices.",
    "body": """
<h2>More covers, more months</h2>
<p>An uncovered terrace in Dubai is busy for part of the year and empty for the rest. A pergola with an adjustable roof, side screens and a few well-placed fans or heaters lets you seat guests outside for far longer. We built the outdoor pergola at <strong>Neem Lounge Restaurant &amp; Cafe</strong>, among other commercial work.</p>
<h2>What commercial clients usually choose</h2>
<ul>
<li>Motorised louvered roofs split into zones, so one area can open while another stays closed</li>
<li>Zip screens or glass on the sides to block wind, dust and insects</li>
<li>LED lighting for evening service, and infrared heaters for winter</li>
<li>Misting or fans for hot evenings</li>
<li>Finishes that match your brand and building</li>
</ul>
<h2>Working around your operation</h2>
<p>We plan fabrication in our Al Quoz workshop so that time on site is short, and we can schedule installation to suit trading hours where possible. Commercial projects often need landlord, mall or authority approval; we provide drawings and technical details for those submissions.</p>
<h2>Beyond pergolas</h2>
<p>We also handle glass balustrades, partitions, aluminium doors and windows, louvers and cladding, so one contractor can take care of the whole outdoor front. See all <a href="/services/">services</a>.</p>
""",
    "faqs": [
      ("Can you install on a rooftop or podium?", "Yes. We check the slab and fixing points first and size posts and anchors for wind at height."),
      ("Can you work outside opening hours?", "We plan installation to keep disruption low, and can discuss phased or out-of-hours work for your site."),
      ("Do you service pergolas you did not install?", "Yes. We repair and service louvre motors, seals, gutters and lighting, and recoat or replace damaged aluminium parts."),
    ] + GENERAL_FAQ[1:2],
    "related": ["motorized-pergola-dubai", "louvered-pergola-dubai", "glass-roof-pergola-dubai"],
  },
]

# ---------------------------------------------------------------------------
# Other services (the company's aluminium and glass work)
# ---------------------------------------------------------------------------
SERVICES = [
  {
    "slug": "aluminium-doors-windows-dubai", "short": "Aluminium doors & windows",
    "title": "Aluminium Doors & Windows Dubai | Sliding, Hinged, Casement",
    "desc": "Made-to-measure aluminium sliding doors, hinged doors and casement or top-hung windows in Dubai, using Schüco, Alumil and Gutmann systems. Free site visit.",
    "h1": "Aluminium doors<br>and <em>windows</em>",
    "lead": "Made-to-measure sliding systems, hinged doors and casement or top-hung windows for villas and buildings, fabricated in Al Quoz and installed by our own crew.",
    "img": "doors", "alt": "Aluminium glass entrance door with sliding and top-hung windows",
    "card": "Sliding, hinged and casement systems made to measure.",
    "body": """
<h2>Systems we fabricate</h2>
<ul><li>Sliding and lift-and-slide doors for terraces and pool fronts</li><li>Hinged entrance and garden doors</li><li>Casement and top-hung windows</li><li>Fixed glazing and combinations of the above</li></ul>
<p>We work with recognised aluminium systems including Schüco, Gutmann, Alumil, EFP by Kömmerling and Altest, and choose glass for heat, sound and safety requirements on each opening.</p>
<h2>Matching your pergola</h2>
<p>When doors, windows and a pergola come from the same workshop, the colours, sightlines and hardware match. Many clients replace their terrace doors at the same time as adding a pergola outside them.</p>
<h2>From survey to handover</h2>
<p>We measure on site, prepare shop drawings, fabricate and glaze in Al Quoz, then install and seal. Recent work includes doors and windows at Jaydeep Villa in Dubai Hills.</p>
""",
    "faqs": [("Which aluminium brands do you use?", "We work with systems including Schüco, Gutmann, Alumil, EFP by Kömmerling and Altest. The right one depends on the size of the opening, performance needs and budget."),
             ("Can you replace old doors without major works?", "In many cases yes. We assess the existing openings at the site visit and explain what is involved.")],
    "related": ["curtain-walls-dubai", "glass-handrails-dubai", "skylights-dubai"],
  },
  {
    "slug": "curtain-walls-dubai", "short": "Curtain walls",
    "title": "Curtain Wall Dubai | Aluminium & Glass Facades",
    "desc": "Aluminium and glass curtain walls for Dubai offices, showrooms and residential buildings. Stick and unitised systems with solar-control glass.",
    "h1": "Aluminium and glass<br><em>curtain</em> walls",
    "lead": "Stick and unitised curtain wall systems for offices, showrooms, villas and residential buildings, from shop drawings to fabrication and installation.",
    "img": "curtain", "alt": "Glass curtain wall building facing the Dubai skyline at sunset",
    "card": "Stick and unitised glazing for villas and buildings.",
    "body": """
<h2>What we deliver</h2>
<ul><li>Stick and unitised curtain wall systems</li><li>Double-glazed, laminated and solar-control glass</li><li>Shop drawings checked against the architect's plans</li><li>Fabrication in our Al Quoz workshop and installation by our crew</li><li>Water and air tightness checks as part of handover</li></ul>
<h2>Recent work</h2>
<p>Our curtain wall projects include the C038 residential building and private villas in Dubai Hills, including Fairway Villa B4.</p>
<h2>Working with consultants and contractors</h2>
<p>We regularly work alongside main contractors and consultants, and we are certified to ISO 9001:2015, ISO 14001:2015 and ISO 45001:2018.</p>
""",
    "faqs": [("Do you work on villas as well as buildings?", "Yes. Many of our curtain wall projects are large glazed elevations on private villas."),
             ("Do you prepare shop drawings?", "Yes. We prepare shop drawings and check them against the architect's plans before fabrication.")],
    "related": ["aluminium-doors-windows-dubai", "cladding-dubai", "skylights-dubai"],
  },
  {
    "slug": "glass-handrails-dubai", "short": "Glass handrails & balustrades",
    "title": "Glass Handrails Dubai | Glass & Stainless Steel Balustrades",
    "desc": "Glass and stainless steel handrails and balustrades for staircases, balconies, terraces and mezzanines in Dubai. Fabricated and installed by our own team.",
    "h1": "Glass handrails<br>and <em>balustrades</em>",
    "lead": "Glass and stainless steel handrails for staircases, balconies, pool terraces and mezzanines, installed across homes, hotels and public spaces.",
    "img": "handrail", "alt": "Glass staircase handrail with a stainless steel top rail",
    "card": "Glass and stainless steel for stairs, balconies and terraces.",
    "body": """
<h2>Options</h2>
<ul><li>Frameless glass balustrades in channel or spigot fixings</li><li>Glass with stainless steel top rails or handrails</li><li>Stainless steel post-and-rail systems</li></ul>
<h2>Where we have installed them</h2>
<p>Handrail projects include Address Hillcrest in Dubai Hills, Emerald Hills Villa, Art Living Center and Sharjah National Park.</p>
<h2>Around pergolas and pools</h2>
<p>Roof terraces with a new pergola often need a balustrade too. Doing both together means one set of drawings for approval and one crew on site.</p>
""",
    "faqs": [("Is frameless glass safe for balconies?", "We use toughened laminated glass and fixings designed for balustrade loads, so the panels stay in place even if one ply breaks.")],
    "related": ["glass-partitions-dubai", "curtain-walls-dubai", "aluminium-doors-windows-dubai"],
  },
  {
    "slug": "skylights-dubai", "short": "Skylights & domes",
    "title": "Skylights Dubai | Glass Skylights, Domes & Walk-on Glass",
    "desc": "Glass skylights and domes with aluminium framing for Dubai villas, lobbies and atriums. Fixed, walk-on and atrium skylights, made and fitted by our team.",
    "h1": "Skylights and<br>glass <em>domes</em>",
    "lead": "Aluminium-framed glass skylights that bring daylight into stairwells, lobbies, atriums and the middle of deep villa plans.",
    "img": "skylight", "alt": "Rectangular glass skylight with an aluminium grid frame",
    "card": "Fixed, walk-on and atrium skylights with aluminium frames.",
    "body": """
<h2>Types</h2>
<ul><li>Fixed flat and pitched skylights</li><li>Walk-on glass panels</li><li>Atrium roofs and domes</li></ul>
<h2>Keeping heat and water out</h2>
<p>We use solar-control and laminated glass, drain the frame properly and test for water tightness, because a skylight that leaks or overheats a room is worse than none.</p>
""",
    "faqs": [("Will a skylight make my room hot?", "We specify solar-control glass and size the opening for the room, so you get daylight without excessive heat.")],
    "related": ["glass-roof-pergola-dubai", "curtain-walls-dubai", "aluminium-doors-windows-dubai"],
  },
  {
    "slug": "glass-partitions-dubai", "short": "Glass partitions",
    "title": "Glass Partitions Dubai | Frameless & Slim-Frame Office Glass",
    "desc": "Framed and frameless glass partitions for Dubai offices and homes. Divide space and keep natural light, with slim black frames or frameless glass.",
    "h1": "Glass <em>partitions</em><br>for offices and homes",
    "lead": "Frameless and slim-frame glass partitions that divide space while keeping natural light moving through it.",
    "img": "partition", "alt": "Black-framed glass partition around an executive office",
    "card": "Frameless and slim-frame glass that keeps the light.",
    "body": """
<h2>Options</h2>
<ul><li>Frameless glass with minimal channels</li><li>Slim aluminium frames, including black finishes</li><li>Glass doors: hinged, pivot and sliding</li><li>Clear, frosted and tinted glass</li></ul>
<h2>Homes and offices</h2>
<p>In offices, glass partitions create meeting rooms without cutting off daylight. At home they are used for studies, wine rooms and kitchen screens.</p>
""",
    "faqs": [("Can you add privacy?", "Yes. Frosted glass, manifestation bands or tinted glass give privacy where it is needed.")],
    "related": ["shower-enclosures-dubai", "glass-handrails-dubai", "aluminium-doors-windows-dubai"],
  },
  {
    "slug": "aluminium-louvers-dubai", "short": "Aluminium louvers",
    "title": "Aluminium Louvers Dubai | Sunbreakers & Screening",
    "desc": "Aluminium louvers and sunbreakers in Dubai for ventilation, plant screening and facade shading. Fixed-blade systems, powder coated to match.",
    "h1": "Aluminium louvers<br>and <em>sunbreakers</em>",
    "lead": "Fixed-blade aluminium louvers for facade shading, ventilation and hiding plant equipment, finished to match the building.",
    "img": "louvers", "alt": "Aluminium louver panel with horizontal blades",
    "card": "Shading, ventilation and plant screening.",
    "body": """
<h2>Uses</h2>
<ul><li>Sunbreakers to shade glazing and cut solar gain</li><li>Screens for AC units and plant areas</li><li>Ventilation louvers for car parks and service rooms</li><li>Privacy screens on terraces and boundary walls</li></ul>
<h2>Finish</h2>
<p>Louvers are powder coated in any RAL colour or a wood effect, and can match a pergola built alongside them.</p>
""",
    "faqs": [("Are these the same as a louvered pergola?", "No. These louvers have fixed blades and are used on walls and facades. A louvered pergola has a roof of blades that rotate.")],
    "related": ["louvered-pergola-dubai", "cladding-dubai", "architectural-metal-works-dubai"],
  },
  {
    "slug": "cladding-dubai", "short": "Cladding",
    "title": "Cladding Dubai | ACP & Metal Panel Facades for Villas",
    "desc": "Aluminium composite (ACP) and metal panel cladding for villa and commercial facades in Dubai, fabricated and installed by our own team.",
    "h1": "Aluminium and<br>metal <em>cladding</em>",
    "lead": "Aluminium composite and metal panel cladding for villa entrances, feature walls and commercial facades.",
    "img": "cladding", "alt": "Grey and white aluminium composite cladding on a modern villa entrance",
    "card": "ACP and metal panel facades.",
    "body": """
<h2>What we install</h2>
<ul><li>Aluminium composite panels (ACP)</li><li>Solid aluminium and metal panels</li><li>Feature walls, fascias and soffits</li></ul>
<p>We prepare drawings, fabricate panels and subframes in Al Quoz and install with our own crew.</p>
""",
    "faqs": [("Can cladding match my pergola?", "Yes. We can coordinate colours and lines so cladding, pergola and windows read as one design.")],
    "related": ["curtain-walls-dubai", "aluminium-louvers-dubai", "architectural-metal-works-dubai"],
  },
  {
    "slug": "architectural-metal-works-dubai", "short": "Architectural metal works",
    "title": "Architectural Metal Works Dubai | Screens & Canopies",
    "desc": "Perforated screens, canopies and custom steel and aluminium fabrication in Dubai, made in our Al Quoz workshop.",
    "h1": "Architectural<br><em>metal</em> works",
    "lead": "Perforated screens, entrance canopies and custom steel and aluminium pieces, made in our own Al Quoz workshop.",
    "img": "metal", "alt": "Perforated metal facade screens and an aluminium canopy",
    "card": "Screens, canopies and custom fabrication.",
    "body": """
<h2>Typical work</h2>
<ul><li>Perforated and laser-cut screens</li><li>Entrance and walkway canopies</li><li>Custom gates, frames and features in steel and aluminium</li></ul>
<p>Because we fabricate in-house, we can take a designer's sketch through drawings to a finished, installed piece.</p>
""",
    "faqs": [("Can you make one-off pieces?", "Yes. Send us drawings or a sketch and we will advise on materials and fabrication.")],
    "related": ["aluminium-louvers-dubai", "cladding-dubai", "car-parking-pergola-dubai"],
  },
  {
    "slug": "shower-enclosures-dubai", "short": "Shower enclosures",
    "title": "Shower Enclosures Dubai | Frameless Glass Shower Screens",
    "desc": "Frameless and semi-framed glass shower enclosures in Dubai: corner, walk-in and in-line, in clear, tinted or frosted glass with black or chrome hardware.",
    "h1": "Frameless shower<br><em>enclosures</em>",
    "lead": "Frameless and semi-framed shower glass made to measure: corner, walk-in and in-line, in clear, tinted or frosted glass.",
    "img": "shower", "alt": "Frameless glass shower enclosure with black hardware",
    "card": "Frameless, corner and walk-in shower glass.",
    "body": """
<h2>Options</h2>
<ul><li>Frameless, semi-framed and walk-in screens</li><li>Corner and in-line enclosures</li><li>Clear, tinted or frosted toughened glass</li><li>Black, chrome or brushed hardware</li></ul>
<p>We measure each opening, because walls and floors are rarely perfectly square, and fit the glass with seals that keep water inside.</p>
""",
    "faqs": [("How long does it take?", "After measuring, the glass is cut and toughened to size, then installed in a short visit. We confirm timing with your quote.")],
    "related": ["glass-partitions-dubai", "glass-handrails-dubai", "aluminium-doors-windows-dubai"],
  },
]

# ---------------------------------------------------------------------------
# Area pages
# ---------------------------------------------------------------------------
AREAS = [
  {"slug": "palm-jumeirah", "name": "Palm Jumeirah", "img": "waterfront",
   "intro": "Beachfront villas on the Palm deal with sea air, open wind and strong reflected light off the water. Pergolas here need careful anchoring and finishes that stand up to salt.",
   "points": ["Louvered roofs that open for the sea breeze and close for midday sun", "Wind sensors on exposed frond plots", "Powder coatings selected for UV and coastal exposure", "Zip screens or glass on the windward side"],
   "approval": "Villas on Palm Jumeirah usually need approval from the community or master developer before outdoor structures go up. We prepare the drawings for the submission."},
  {"slug": "dubai-hills-estate", "name": "Dubai Hills Estate", "img": "villa_pool",
   "intro": "We have worked on several projects in Dubai Hills Estate, including doors and windows at Jaydeep Villa, curtain walls at Fairway Villa B4 and handrails at Address Hillcrest. Pergolas are a natural next step for garden and pool terraces here.",
   "points": ["Wall-mounted louvered pergolas over living-room terraces", "Freestanding pergolas beside pools and golf-course gardens", "Colour-matched to existing aluminium frames", "Glass sides to make a winter room"],
   "approval": "Dubai Hills Estate has design guidelines for exterior changes, and community approval is normally needed. We prepare the drawings for your application."},
  {"slug": "arabian-ranches", "name": "Arabian Ranches", "img": "patio_pool",
   "intro": "Arabian Ranches villas have generous gardens but little natural shade. A pergola turns a hot back garden into an outdoor living room for most of the year.",
   "points": ["Large freestanding louvered roofs split into motorised modules", "Outdoor kitchen and barbecue covers", "Car parking pergolas in the driveway", "LED lighting and fans for evenings"],
   "approval": "Community approval is commonly required for pergolas and car shades in Arabian Ranches. We provide drawings for the submission."},
  {"slug": "emirates-hills", "name": "Emirates Hills", "img": "villa_dusk",
   "intro": "Large plots and custom architecture in Emirates Hills call for pergolas designed around the house rather than picked from a catalogue.",
   "points": ["Long-span louvered roofs over pool terraces", "Glass roof links between villa wings", "Custom finishes to suit the architecture", "Integrated lighting, heating and screens"],
   "approval": "Exterior works in Emirates Hills typically need community approval. We prepare the technical drawings."},
  {"slug": "jumeirah", "name": "Jumeirah", "img": "villa_white",
   "intro": "Jumeirah villas range from older family homes to new builds, often on tighter plots close to the beach. Pergolas here are about making every metre of garden usable.",
   "points": ["Wall-mounted pergolas over side and back gardens", "Fixed slatted roofs for side yards", "Car parking pergolas", "Glass roof breakfast areas"],
   "approval": "Approval requirements vary by plot and building type in Jumeirah. We check what applies at the site visit and prepare drawings if needed."},
  {"slug": "dubai-marina", "name": "Dubai Marina", "img": "commercial",
   "intro": "In Dubai Marina the projects are mostly penthouse terraces, podium gardens and restaurant fronts, where wind at height and building rules shape the design.",
   "points": ["Rooftop and terrace pergolas anchored for wind at height", "Restaurant and cafe outdoor seating covers", "Glass balustrades alongside the pergola", "Compact modules that fit lift and access limits"],
   "approval": "Terrace and podium works usually need approval from building management or the landlord. We supply drawings and technical details."},
  {"slug": "damac-hills", "name": "DAMAC Hills", "img": "villa_pool2",
   "intro": "Townhouses and villas in DAMAC Hills often have compact gardens that face the golf course or parks. A well-sized pergola adds a shaded room without crowding the garden.",
   "points": ["Wall-mounted louvered pergolas for townhouse gardens", "Fixed roofs for side passages", "Zip screens for privacy", "Lighting for evening use"],
   "approval": "Community approval is usually needed for pergolas in DAMAC Hills. We prepare the drawings for your request."},
  {"slug": "jumeirah-golf-estates", "name": "Jumeirah Golf Estates", "img": "golden_pool",
   "intro": "Villas in Jumeirah Golf Estates open onto fairways and pools, and owners want shade that does not block the view.",
   "points": ["Slim-profile louvered roofs", "Glass roof pergolas to keep sightlines", "Pool-side freestanding pergolas", "Colour-matched frames"],
   "approval": "Exterior changes generally need community approval. We provide drawings for the submission."},
]

# ---------------------------------------------------------------------------
# Guides (blog). Add new guides here; the SEO plan in docs/ lists upcoming topics.
# ---------------------------------------------------------------------------
GUIDES = [
  {
    "slug": "pergola-zip-screens-dubai", "date": "2026-12-16", "img": "motorized",
    "alt": "Motorised louvered aluminium pergola over a villa terrace, ready for side zip screens",
    "title": "Zip Screens for Pergolas in Dubai: Shade, Privacy, Insects",
    "h1": "Zip screens for<br>pergolas in <em>Dubai</em>",
    "desc": "How pergola zip screens work, what they do against low sun, dust, wind, mosquitoes and neighbours, which fabric to choose, and when glass is a better fit.",
    "summary": "Vertical screens that close the sides of a pergola against low sun, dust, insects and prying eyes.",
    "body": """
<p>A pergola roof handles the midday sun. The problem in Dubai is often the side: low sun in the late afternoon, sand blown in on a windy day, mosquitoes after sunset, or a neighbour's window looking straight onto the terrace. Zip screens close those sides without building walls.</p>
<h2 id="what">What a zip screen is</h2>
<p>A zip screen is a vertical fabric blind that runs down between two side channels. A zip-like strip is welded along both edges of the fabric and locks into the channels, so the screen stays taut and does not flap or leave a gap at the sides, unlike an ordinary roller blind. The roller sits in a box at the top, usually hidden in or under the pergola beam, and a motor raises and lowers it.</p>
<h2 id="why">What it does on a Dubai terrace</h2>
<ul>
<li><strong>Low sun:</strong> blocks the hot western sun that slides under the roof after 3 pm.</li>
<li><strong>Dust and sand:</strong> keeps most blown sand off cushions and floors on windy days.</li>
<li><strong>Insects:</strong> a closed screen with its edges locked in the channels keeps most mosquitoes out in the evening.</li>
<li><strong>Privacy:</strong> closes off the view from neighbouring villas, roads or towers.</li>
<li><strong>Heat:</strong> stopping sun before it hits the floor and walls keeps the space under the pergola cooler.</li>
</ul>
<h2 id="fabric">Choosing the fabric</h2>
<p>Screens come in different openness levels. A more open weave keeps the view and lets the breeze through while cutting glare. A tighter weave gives more privacy and shade but blocks more of the view. Darker colours usually let you see out better than light ones. Ask for samples and look at them on site, at the time of day you will use the terrace.</p>
<h2 id="motor">Motors and controls</h2>
<p>On a <a href="/pergolas/motorized-pergola-dubai/">motorised pergola</a>, the screens can run on the same remote, wall switch or app as the roof. A wind sensor can raise them automatically in strong gusts. Plan the cabling before the pergola is installed, so nothing runs along the posts later.</p>
<h2 id="wind">Wind and size limits</h2>
<p>Every screen has a maximum width and drop, and a wind rating. On roof terraces and open sea-facing plots, wide openings may need to be split into two screens with an extra post. A good installer checks this at the site visit rather than after the screens arrive.</p>
<h2 id="glass">Zip screens or glass sides?</h2>
<p>Zip screens are lighter, cheaper and roll away completely, so the terrace still feels open. Sliding or guillotine glass keeps out more wind and noise and makes the pergola usable as a winter room, especially with heaters. Many villas use both: glass on the windward side, screens on the others. Our <a href="/guides/pergola-ideas-dubai-villas/">pergola ideas guide</a> shows a few layouts.</p>
<h2 id="care">Looking after them</h2>
<p>Lower the screens now and then and brush or rinse off the dust with plain water. Raise them only when dry, and raise them in strong wind unless a sensor does it for you. See our <a href="/guides/pergola-maintenance-dubai/">maintenance guide</a> for the rest of the pergola.</p>
<p>Thinking of adding screens to a new or existing pergola? <a href="/contact/">Book a free site visit</a> and we will measure each side and show you fabric samples.</p>
""",
    "faqs": [
      ("Can zip screens be added to an existing pergola?", "Usually yes, as long as there is a solid beam or frame to fix the top box to and a straight post or wall for the side channels. We check this at the site visit."),
      ("Do zip screens keep out mosquitoes?", "When closed, the fabric edges lock into the side channels, so there is no gap at the sides. With a good seal at the bottom, they keep most insects out."),
      ("Are zip screens waterproof?", "Most zip screen fabrics are designed for sun, wind and insects, not heavy rain. For rain and winter use, glass sides are the better choice."),
    ],
  },
  {
    "slug": "choose-pergola-installation-company-dubai", "date": "2026-12-16", "img": "pergola",
    "alt": "Installed grey aluminium louvered pergola over a villa patio in Dubai",
    "title": "How to Choose a Pergola Installation Company in Dubai",
    "h1": "How to choose a<br>pergola <em>installer</em> in Dubai",
    "desc": "Nine questions to ask before you hire a pergola installation company in Dubai: workshop, site survey, wind design, approvals, motors, quote and aftercare.",
    "summary": "Nine questions that separate a good pergola installer from a risky one, before you pay a deposit.",
    "body": """
<p>Most pergola problems in Dubai do not come from the product. They come from the installation: a post anchored into a weak slab, a gutter that drains onto the neighbour's wall, a motor nobody can service a year later. Choosing who installs your pergola matters as much as choosing the roof. These are the questions we would ask if we were in your place.</p>
<h2 id="workshop">1. Do they fabricate it themselves?</h2>
<p>An installer with its own workshop can cut the system to your exact measurements, change a colour or a post position, and replace a damaged part later. A company that only resells a fixed kit has less room to adjust. Ask where the aluminium is cut and powder coated, and whether you can visit.</p>
<h2 id="crew">2. Who actually installs it?</h2>
<p>Ask whether their own team does the installation or whether it is subcontracted. The people who fabricated the frame know how it goes together, and one company stays responsible from drawing to handover.</p>
<h2 id="survey">3. Did they visit before quoting?</h2>
<p>A price given over the phone is a guess. A proper quote follows a site survey: measuring the area, checking the slab or ground, finding fixing points, the nearest power for motors and lighting, and where rainwater will go.</p>
<h2 id="wind">4. How did they size the posts and anchors?</h2>
<p>Dubai roofs and open plots see strong gusts, especially during shamal winds. On a rooftop or an exposed garden, ask how the beam depth, post size and anchors were chosen for your site. A good installer explains it in plain words.</p>
<h2 id="approval">5. Will they prepare the approval drawings?</h2>
<p>Most Dubai master communities ask for drawings before work starts. An installer that prepares them saves you weeks. Our <a href="/guides/pergola-approval-noc-dubai/">approval guide</a> explains the usual steps.</p>
<h2 id="system">6. Which system and motor are they using?</h2>
<p>For a <a href="/pergolas/louvered-pergola-dubai/">louvered</a> or <a href="/pergolas/motorized-pergola-dubai/">motorised pergola</a>, ask for the name of the profile system and the motor, and whether spare parts are available locally. You want parts you can still get in five years.</p>
<h2 id="quote">7. Is the quote itemised?</h2>
<p>A fair quote lists the roof, motors, sensors, lighting, screens, glass and installation separately, with a drawing. That lets you compare companies properly and drop extras you do not need. Our <a href="/guides/pergola-cost-dubai/">cost guide</a> explains what moves the price.</p>
<h2 id="portfolio">8. Can you see real projects?</h2>
<p>Ask for photos of finished work similar to yours, ideally in your community, and look at details: how the gutters are hidden, how the posts meet the floor, how neat the cabling is. You can browse ours on the <a href="/projects/">projects page</a>.</p>
<h2 id="aftercare">9. What happens after handover?</h2>
<p>Ask who you call if the roof leaks or a motor stops, how quickly they respond, and whether they offer servicing. Read our <a href="/guides/pergola-maintenance-dubai/">maintenance guide</a> to see what a pergola needs over the years.</p>
<h2 id="us">How we work</h2>
<p>Eco Pergola has designed, fabricated and installed aluminium and glass works in the UAE for more than ten years. We fabricate in our own workshop in Al Quoz Industrial Area 3, install with our own crew, prepare the drawings for community approval, and work with established systems such as Schüco, Gutmann and Alumil. Every quote follows a free site visit and comes itemised with a drawing.</p>
<p>Ready to compare? <a href="/contact/">Book a free site visit</a>, or send photos of your space on WhatsApp for an early budget range.</p>
""",
    "faqs": [
      ("How long does pergola installation take in Dubai?", "Once the design is approved, fabrication usually takes a few weeks and installation on site takes a few days, depending on size, roof type and access. Community approval, if needed, comes before that."),
      ("Do I need approval to install a pergola in my community?", "In most Dubai master communities, yes. The community normally asks for drawings before work starts. We prepare these drawings as part of our process."),
      ("Is the site visit free?", "Yes. We visit, measure and advise free of charge, then send a written, itemised quote with a drawing."),
    ],
  },
  {
    "slug": "bioclimatic-pergola-dubai", "date": "2026-12-08", "img": "louvered",
    "alt": "Bioclimatic louvered aluminium pergola with LED lighting over a terrace in Dubai",
    "title": "Bioclimatic Pergola in Dubai: How It Works",
    "h1": "Bioclimatic pergolas:<br>how they <em>work</em> in Dubai",
    "desc": "What a bioclimatic pergola is, how the rotating aluminium blades control sun, air and rain, and what to check before buying one for a Dubai villa or restaurant.",
    "summary": "Rotating blades, hidden gutters and sensors: how a bioclimatic roof manages Dubai sun, heat and the odd downpour.",
    "body": """
<p>"Bioclimatic pergola" sounds like marketing, but it describes something simple: a pergola whose roof is made of aluminium blades that rotate, so you can adjust it to the climate at that moment. In Dubai that means a different setting at 7 am in January, 1 pm in July and 9 pm on a breezy evening in March.</p>
<h2 id="how">How the roof works</h2>
<p>The roof is a row of extruded aluminium blades held between two beams. A pivot at each end lets all the blades turn together, from fully closed to about 135 degrees. When closed, the blades overlap and act like a solid roof. As they open, they let in filtered light and let warm air escape upward.</p>
<p>Each blade has a channel along its edge. When it rains and the roof is closed, water runs along those channels into gutters hidden inside the beams, then down through the posts. You see no external downpipes.</p>
<h2 id="dubai">Why it suits Dubai</h2>
<ul>
<li><strong>Summer midday:</strong> close the roof for full shade over the terrace.</li>
<li><strong>Summer evening:</strong> open the blades part way so the heat trapped under the roof rises out and the breeze gets through.</li>
<li><strong>Winter:</strong> open fully and turn the blades to let the low sun warm the terrace.</li>
<li><strong>Rain or a dust storm:</strong> close the roof; a rain sensor can do it automatically.</li>
</ul>
<p>A fixed roof can only give you one of those. That flexibility is the whole point of a bioclimatic roof.</p>
<h2 id="parts">What a good system includes</h2>
<ul>
<li>Extruded aluminium blades and beams, with stainless steel fixings</li>
<li>Concealed gutters and downpipes inside the frame</li>
<li>A motor per module, with remote, wall switch or app control</li>
<li>Optional rain and wind sensors</li>
<li>Powder coating chosen for UV resistance, in a RAL colour or wood effect</li>
<li>Posts and anchors sized for the wind at your site</li>
</ul>
<h2 id="extras">Turning it into an outdoor room</h2>
<p>The frame is a base for extras: LED strips along the beams, infrared heaters, ceiling fans or misting for hot nights, and vertical zip screens or sliding glass on the sides. Most can be added later without changing the structure. See <a href="/pergolas/motorized-pergola-dubai/">motorised pergolas</a> for the control options.</p>
<h2 id="check">What to check before you buy</h2>
<ol>
<li><strong>Who fabricates it.</strong> A contractor with its own workshop can adjust sizes and finishes to your site, and can service it later.</li>
<li><strong>Drainage.</strong> Ask where the water goes when the roof is closed, and how the gutters are cleaned.</li>
<li><strong>Wind design.</strong> On rooftops and open plots, ask how the posts and anchors were sized.</li>
<li><strong>Approval drawings.</strong> Most Dubai communities want drawings before you build. See our <a href="/guides/pergola-approval-noc-dubai/">approval guide</a>.</li>
<li><strong>An itemised quote.</strong> Motors, sensors, lighting and screens should be listed separately so you can compare.</li>
</ol>
<h2 id="vs">Bioclimatic vs other roofs</h2>
<p>If you only need constant shade, a <a href="/pergolas/aluminium-pergola-dubai/">fixed aluminium pergola</a> costs less and has no moving parts. If daylight matters most, a <a href="/pergolas/glass-roof-pergola-dubai/">glass roof</a> may suit you better. For most villa terraces used all year, the bioclimatic roof is the most flexible choice. Our <a href="/guides/louvered-vs-fixed-pergola/">louvered vs fixed comparison</a> sets out the differences.</p>
<p>Want to see what would work on your terrace? <a href="/contact/">Book a free site visit</a> and we will measure, advise and send a written quote with a drawing.</p>
""",
  },
  {
    "slug": "pergola-cost-dubai", "date": "2026-12-07", "img": "pergola",
    "alt": "Grey louvered aluminium pergola over a villa patio in Dubai",
    "title": "What Affects the Cost of a Pergola in Dubai?",
    "h1": "What affects the<br>cost of a <em>pergola</em> in Dubai?",
    "desc": "The seven things that decide the price of a pergola in Dubai, from roof type and size to motors, finishes and approval, and how to get an accurate quote.",
    "summary": "Roof type, size, spans, motors, finishes and extras: what really moves the number on a pergola quote.",
    "body": """
<p>Ask five companies for a pergola price over the phone and you will get five very different numbers. That is because a pergola is not a product off a shelf. The price comes from a handful of decisions, and once you know what they are, it is much easier to compare quotes fairly.</p>
<h2 id="roof">1. The type of roof</h2>
<p>This is the biggest single factor. A fixed slatted aluminium roof is the simplest. A solid panel roof adds gutters and falls. A glass roof adds laminated or tinted glass. A louvered roof adds rotating blades, pivots and drainage channels, and usually a motor. See <a href="/guides/louvered-vs-fixed-pergola/">louvered vs fixed</a> for how to choose.</p>
<h2 id="size">2. Covered area and spans</h2>
<p>More square metres means more aluminium, but spans matter just as much. Wide spans between posts need deeper beams, and very large roofs are split into modules. Moving a post to a better spot can sometimes save money without losing anything you care about.</p>
<h2 id="motors">3. Motors and controls</h2>
<p>Each module of a motorised louvered roof has its own motor. Remote, wall switch and app control, plus rain and wind sensors, each add a little. On small pergolas, a manual crank is an option.</p>
<h2 id="finish">4. Finish and colour</h2>
<p>Standard RAL powder coats and wood-effect finishes are priced differently. Matching an existing window frame colour is usually straightforward.</p>
<h2 id="extras">5. Extras</h2>
<p>LED strips, infrared heaters, fans, misting lines, zip screens and sliding or guillotine glass sides are all priced separately. Many can be added later, so you can start with the roof and grow it.</p>
<h2 id="site">6. The site</h2>
<p>A ground-floor garden with a good slab is the easy case. Rooftops need fixing points checked and anchors sized for wind at height. Long cable runs to the nearest power point, difficult access or work near a pool all affect the labour.</p>
<h2 id="approval">7. Drawings and approvals</h2>
<p>Many Dubai communities require a no-objection letter before you build. A contractor who prepares the drawings for you saves time and avoids rework.</p>
<h2 id="quote">How to get an accurate quote</h2>
<ol><li>Send photos of the space and rough measurements on WhatsApp for an early budget range.</li><li>Book a free site visit so the area, slab and fixing points can be measured.</li><li>Ask for an itemised quote with a drawing, so you can see exactly what is included.</li></ol>
<p>That is how we work at Eco Pergola. <a href="/contact/">Book a free site visit</a>, or message us on WhatsApp with a few photos.</p>
""",
  },
  {
    "slug": "louvered-vs-fixed-pergola", "date": "2026-12-07", "img": "louvered",
    "alt": "Louvered aluminium pergola with LED lighting over a waterfront terrace",
    "title": "Louvered vs Fixed Pergola: Which Suits a Dubai Villa?",
    "h1": "Louvered vs fixed:<br>which pergola <em>suits</em> you?",
    "desc": "A plain comparison of louvered (bioclimatic) and fixed aluminium pergolas for Dubai: shade, rain, airflow, maintenance and cost, with a simple way to decide.",
    "summary": "Adjustable blades or a simple fixed roof? A side-by-side look for Dubai weather.",
    "body": """
<p>Both are good products. They solve slightly different problems, and the right one depends on how you will use the space.</p>
<h2>At a glance</h2>
<table><thead><tr><th></th><th>Louvered</th><th>Fixed slatted</th><th>Fixed solid</th></tr></thead>
<tbody>
<tr><td>Adjustable shade</td><td>Yes, closed to about 135°</td><td>No</td><td>No</td></tr>
<tr><td>Rain cover</td><td>Yes, when closed</td><td>No</td><td>Yes</td></tr>
<tr><td>Airflow through roof</td><td>Yes, when open</td><td>Yes</td><td>No</td></tr>
<tr><td>Winter sun</td><td>Yes</td><td>Partial</td><td>No</td></tr>
<tr><td>Moving parts</td><td>Blades, motor</td><td>None</td><td>None</td></tr>
<tr><td>Relative cost</td><td>Higher</td><td>Lowest</td><td>Middle</td></tr>
</tbody></table>
<h2>Choose louvered if…</h2>
<ul><li>You use the space at different times of day and want to change the light</li><li>You want winter sun and summer shade from the same roof</li><li>You want rain cover without losing airflow the rest of the time</li><li>You plan to add glass or screens to make an all-season room</li></ul>
<h2>Choose fixed if…</h2>
<ul><li>You only need constant shade, for example over a car or a side passage</li><li>You want no moving parts and the lowest maintenance</li><li>Budget matters more than flexibility</li></ul>
<h2>A middle path</h2>
<p>Some villas use both: a louvered roof over the main terrace and fixed slatted roofs over the car park and side yard, in the same colour so they read as one design.</p>
<p>See <a href="/pergolas/louvered-pergola-dubai/">louvered pergolas</a> and <a href="/pergolas/aluminium-pergola-dubai/">fixed aluminium pergolas</a>, or <a href="/contact/">ask us</a> to quote both.</p>
""",
  },
  {
    "slug": "pergola-approval-noc-dubai", "date": "2026-12-07", "img": "villa_sky",
    "alt": "Modern white villa in Dubai under a clear sky",
    "title": "Pergola Approval in Dubai: Do You Need a NOC?",
    "h1": "Pergola approval in Dubai:<br>do you need a <em>NOC</em>?",
    "desc": "Many Dubai communities ask for a no-objection certificate before you install a pergola. What is usually needed, who issues it and how drawings help.",
    "summary": "What community approval usually involves, and how to avoid delays.",
    "body": """
<p>In many Dubai villa and townhouse communities you cannot simply put up a pergola. The community or master developer wants to see what you are building first, and issues a no-objection certificate (NOC) or similar approval. Rules differ between communities and change over time, so always check the current requirements with your community management.</p>
<h2>What is usually asked for</h2>
<ul><li>A drawing showing the pergola's position on the plot and its distance from boundaries</li><li>Elevations showing height and how it relates to the villa</li><li>Material and colour details</li><li>Sometimes a contractor trade licence and a fee</li></ul>
<h2>Who issues it</h2>
<p>Usually the master developer or the community management company. For apartments and podium terraces it is often the building management or landlord. Commercial premises may also need mall, landlord or authority approval.</p>
<h2>How we help</h2>
<p>We prepare the drawings for your submission as part of our process, so the design you approve with us is the design you submit. If the community asks for changes, we revise the drawings.</p>
<h2>Before you start</h2>
<ol><li>Ask your community management for their current guidelines.</li><li>Book a site visit so we can design within those rules.</li><li>Submit the drawings, then schedule fabrication once approval comes through.</li></ol>
<div class="note">This guide is general information, not legal advice. Requirements vary by community.</div>
""",
  },
  {
    "slug": "pergola-maintenance-dubai", "date": "2026-12-07", "img": "motorized",
    "alt": "Motorised louvered aluminium pergola over a villa patio",
    "updated": "2026-12-14",
    "title": "Pergola Maintenance & Repair in Dubai: A Care Guide",
    "h1": "Looking after a pergola<br>in Dubai <em>heat</em> and dust",
    "desc": "How to look after an aluminium or louvered pergola in Dubai: cleaning blades and gutters, coastal salt, motors and seals, and signs it needs a repair.",
    "summary": "A short routine that keeps blades, gutters and motors working.",
    "body": """
<p>Aluminium pergolas need far less care than timber, but sand, humidity and the odd heavy shower still take their toll if nothing is done. A short routine keeps everything working.</p>
<h2>Every few weeks</h2>
<ul><li>Rinse the blades or roof with water, especially after dusty or windy days</li><li>Open louvered blades fully and rinse along the drainage channels</li><li>Wipe the posts and beams with a soft cloth and mild soapy water</li></ul>
<h2>Before the winter rains</h2>
<ul><li>Check gutters and downpipes are clear of sand and leaves</li><li>Run the roof through a full open and close cycle and listen for strain</li><li>Test the rain sensor if you have one</li></ul>
<h2>Near the sea: rinse more often</h2>
<p>On the Palm, in Dubai Marina and in other waterfront homes, salt settles on the frame along with the dust. Powder-coated aluminium resists it well, but salt left in place for months can mark the finish and stiffen moving parts. Rinse with fresh water more often than an inland villa would, and pay attention to fixings, blade pivots and the bottom of the posts. See our notes for <a href="/areas/palm-jumeirah/">Palm Jumeirah</a> homes.</p>
<h2>Motors, sensors and lighting</h2>
<p>On a <a href="/pergolas/motorized-pergola-dubai/">motorised pergola</a>, the motor and sensors sit inside the frame, so most care is about keeping water and dirt away from them. Run the roof through a full cycle every week or two, even in the hot months when you leave it closed, so the pivots do not stiffen. Keep the rain sensor free of dust, as a dirty sensor can close the roof when it is not raining, or miss a shower. If LED strips flicker, switch them off and have the connection checked rather than leaving them on.</p>
<h2>Avoid</h2>
<ul><li>Abrasive pads and solvent cleaners, which damage powder coating</li><li>Pressure washers aimed directly at seals and motor housings</li><li>Forcing blades by hand on a motorised roof, which can strain the drive</li><li>Hanging plants, fans or heaters from the blades unless the system was designed for them</li></ul>
<h2>When to call for a service</h2>
<p>If blades stop moving together, the motor sounds strained, water drips where it did not before, or LED strips fail, it is time for a check. We service louvre motors, seals, gutters and lighting, and recoat or replace damaged parts, including on pergolas installed by other companies. Send photos or a short video on WhatsApp and we can usually tell you what is wrong before we visit, or <a href="/contact/">contact us</a>. If you are still choosing a roof, our <a href="/pergolas/louvered-pergola-dubai/">louvered pergola</a> page explains how the blades and hidden gutters work.</p>
""",
    "faqs": [
      ("How often should a louvered pergola be serviced?", "Regular rinsing at home does most of the work. A professional check once a year, ideally before the winter rains, is enough for most villas. Coastal or very dusty sites benefit from more frequent checks."),
      ("Can you repair a pergola that another company installed?", "Yes. We service louvre motors, seals, gutters and lighting, and recoat or replace damaged aluminium parts, including on pergolas installed by other companies."),
      ("Why does my louvered roof leak when the blades are closed?", "The usual causes are gutters or downpipes blocked with sand and leaves, worn blade seals, or blades that no longer close fully. Clear the gutters first; if it still leaks, book a check."),
    ],
  },
  {
    "slug": "pergola-ideas-dubai-villas", "date": "2026-12-07", "img": "patio_pool",
    "alt": "Covered patio with seating and pool view",
    "title": "Pergola Ideas for Dubai Villas: Pool, Garden, Roof, Driveway",
    "h1": "Pergola ideas for<br>Dubai <em>villas</em>",
    "desc": "Practical pergola ideas for Dubai villas: pool-side lounges, outdoor kitchens, roof terraces, glass winter rooms and car parking, with what each needs.",
    "summary": "Five ways villa owners use pergolas, and what each layout needs.",
    "body": """
<h2>1. The pool-side lounge</h2>
<p>A freestanding louvered pergola beside the pool gives shade for daybeds at noon and opens for evening swims. Add a wind sensor if the garden is exposed, and LED strips for night.</p>
<h2>2. The outdoor kitchen</h2>
<p>Barbecues and outdoor kitchens need shade, airflow and somewhere for smoke to go. A louvered roof can be opened above the grill and closed over the dining table.</p>
<h2>3. The roof terrace</h2>
<p>Roofs get the most sun and the most wind. Fixing points and anchors matter more than anywhere else. A fixed slatted or louvered roof with zip screens on the windward side works well.</p>
<h2>4. The winter room</h2>
<p>Put sliding or guillotine glass between the posts of a louvered or glass roof pergola, add infrared heaters, and the terrace becomes a room you use from November to March.</p>
<h2>5. The driveway</h2>
<p>A <a href="/pergolas/car-parking-pergola-dubai/">car parking pergola</a> in the same colour as the terrace pergola keeps cars cool and makes the front of the villa look finished.</p>
<p>Want help picking? <a href="/contact/">Book a free site visit</a>.</p>
""",
  },
]

# Contextual links to the matching page on our main UAE site, ecopergola.ae.
# One link per page, descriptive anchor text, pointing at the closest topic.
AE = "https://ecopergola.ae"
AE_LINKS = {
    # pergolas
    "louvered-pergola-dubai": ("/services/louvered-pergola-dubai", "louvered pergola systems and recent installs on ecopergola.ae"),
    "motorized-pergola-dubai": ("/services/motorized-pergola-dubai", "motorised pergola options on our main UAE site"),
    "aluminium-pergola-dubai": ("/services/aluminium-pergola-dubai", "aluminium pergola designs at Eco Pergola UAE"),
    "glass-roof-pergola-dubai": ("/services/glass-roof-pergola-dubai", "glass roof pergola projects on ecopergola.ae"),
    "car-parking-pergola-dubai": ("/services/car-parking-pergola-dubai", "car parking pergola work in the UAE"),
    "commercial-pergola-dubai": ("/services/commercial-pergola-dubai", "commercial pergola projects on ecopergola.ae"),
    # services
    "aluminium-doors-windows-dubai": ("/services/aluminium-doors-windows-dubai", "aluminium doors and windows on ecopergola.ae"),
    "curtain-walls-dubai": ("/services/curtain-walls-dubai", "curtain wall systems on our main UAE site"),
    "glass-handrails-dubai": ("/services/glass-handrail-dubai", "glass handrail installations on ecopergola.ae"),
    "skylights-dubai": ("/services/skylight-dubai", "skylight projects at Eco Pergola UAE"),
    "glass-partitions-dubai": ("/services/glass-partition-dubai", "glass partition work on ecopergola.ae"),
    "aluminium-louvers-dubai": ("/services/louvers-dubai", "aluminium louver systems on our main UAE site"),
    "cladding-dubai": ("/services/cladding-dubai", "cladding projects on ecopergola.ae"),
    "architectural-metal-works-dubai": ("/services/architectural-metal-works-dubai", "architectural metal works at Eco Pergola UAE"),
    "shower-enclosures-dubai": ("/services/shower-enclosure-dubai", "shower enclosure range on ecopergola.ae"),
    # guides
    "bioclimatic-pergola-dubai": ("/guides/bioclimatic-pergola-dubai", "bioclimatic pergola guide on ecopergola.ae"),
    "pergola-cost-dubai": ("/guides/pergola-cost-dubai", "pergola cost breakdown on our main UAE site"),
    "louvered-vs-fixed-pergola": ("/guides/louvered-vs-fixed-roof-pergola", "louvered vs fixed roof comparison on ecopergola.ae"),
    "pergola-approval-noc-dubai": ("/guides/pergola-approval-dubai-communities", "community-by-community approval notes on ecopergola.ae"),
    "pergola-maintenance-dubai": ("/guides/motorized-pergola-maintenance-dubai", "motorised pergola maintenance guide on ecopergola.ae"),
    "choose-pergola-installation-company-dubai": ("/services/pergola-dubai", "pergola installation in Dubai by Eco Pergola, on our main website"),
    "pergola-zip-screens-dubai": ("/services/motorized-pergola-dubai", "motorised pergola options on ecopergola.ae"),
    "pergola-ideas-dubai-villas": ("/guides/best-pergola-for-dubai", "guide to choosing the best pergola for Dubai on ecopergola.ae"),
}
