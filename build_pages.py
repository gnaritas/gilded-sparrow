#!/usr/bin/env python3
"""Generate The Gilded Sparrow (New Braunfels, Texas) — template v2 pages.
All copy comes from the prospect card's verified facts (Community Impact article
2026-11-27, the shop's own Facebook page intro, Nominatim geocode);
hours and prices are NOT published by any source and are never stated.
Design: gilded-cream gallery paper, warm ink, gold-leaf banding, studio teal +
clay pops; hand-drawn inline SVG sparrow. System Georgia serif display + system sans body.
"""
import json, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
FACTS = json.load(open(os.path.join(HERE, "site_facts.json")))
ORIGIN = "https://gilded-sparrow-demo.up.railway.app"
SITE = "The Gilded Sparrow"
CITY = "New Braunfels"
STATE = "TX"
STATE_FULL = "Texas"
ADDR1 = "974 W San Antonio St"
CITYSTATEZIP = f"{CITY}, {STATE} {FACTS['zip']}"
MAPQ = f"974+W+San+Antonio+St,+{CITY},+{STATE}+78130"
PHONE = FACTS["phone"]                       # (830) 481-6446 — own FB Page intro
TEL = "tel:" + FACTS["phone_e164"]           # +183****6446
EMAIL = FACTS["email"]                       # thegildedsparrow.nbtx@gmail.com — own FB Page intro
FB = "https://www.facebook.com/people/The-Gilded-Sparrow/61594451815149/"
LAT, LNG = float(FACTS["lat"]), float(FACTS["lon"])
TODAY = date.today().isoformat()
DESC_HOME = ("A walk-in art studio for kids and adults at 974 W San Antonio St, New Braunfels, "
             "Texas — behind The ARTitude Cottage. Premade art kits you make in the studio or "
             "take home. Opened November 14, 2026 by retired art teacher Elise Craig. Call "
             + PHONE + ".")

def head(title, path, desc, ld=None, og=SITE):
    ld_blk = (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
              if ld else "")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{og}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ORIGIN}/og.png">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld_blk}
</head>
<body>
<!-- BUILT-{TODAY} -->
<a class="skip" href="#main">Skip to content</a>
"""

def header(active):
    def item(href, label):
        cur = ' class="active"' if href == active else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="/"><span class="mark" aria-hidden="true"><svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#26221C"/><path d="M32 52 L12 40 L18 52 L10 58 L32 62 Z" fill="#C99A3A"/><path d="M30 58 C28 44 40 34 54 34 C66 34 72 42 72 50 C72 60 62 68 50 68 C40 68 32 64 30 58 Z" fill="#E4C56B"/><path d="M38 50 Q50 42 62 50 Q54 58 42 56 Z" fill="#8A6317"/><circle cx="64" cy="42" r="11" fill="#E4C56B"/><path d="M74 38 L86 43 L74 48 Z" fill="#C99A3A"/><circle cx="66" cy="41" r="2.4" fill="#26221C"/></svg></span><span class="word">The Gilded Sparrow<small>Walk-in art studio · 974 W San Antonio St · New Braunfels, TX</small></span></a>
<nav aria-label="Primary"><ul>
{item("/", "Home")}
{item("/offerings", "What we make")}
{item("/walk-in-art-new-braunfels", "Walk-in art")}
{item("/art-kits-new-braunfels", "Art kits")}
{item("/visit", "Visit")}
<li><a class="btn" href="/contact">Say hello</a></li>
</ul></nav>
</div></header>"""

def FOOTER(noline=False):
    # identical NAP footer on every page (_verify gate): same call CTA everywhere
    cta = f'<a class="btn big gold" href="{TEL}">Call {PHONE}</a>'
    return f"""<footer class="site"><div class="wrap">
<div class="footgrid">
  <div class="footline">
    <p class="fname">{SITE}</p>
    <address>{ADDR1}<br>{CITYSTATEZIP}</address>
    <p class="callrow">{cta}</p>
    <p class="callrow"><a href="{TEL}">{PHONE}</a> &nbsp;·&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  <nav class="footnav" aria-label="Footer"><ul>
    <li><a href="/offerings">What we make</a></li>
    <li><a href="/walk-in-art-new-braunfels">Walk-in art</a></li>
    <li><a href="/art-kits-new-braunfels">Premade art kits</a></li>
    <li><a href="/visit">Visit &amp; directions</a></li>
    <li><a href="/contact">Contact</a></li>
    <li><a href="/privacy">Privacy</a></li>
  </ul></nav>
  <ul class="footlinks">
    <li><a href="{FB}" rel="noopener">Facebook</a></li>
    <li><a href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">Directions</a></li>
  </ul>
</div>
<p class="copyline">© {date.today().year} {SITE} · {ADDR1}, {CITYSTATEZIP} · {PHONE}</p>
</div></footer>
</body>
</html>"""

def MAPBLOCK(id_, h):
    return (f'<div class="mapcell"><iframe title="Map: {SITE}, {ADDR1}, {CITYSTATEZIP}" '
            f'src="https://maps.google.com/maps?q={MAPQ}&output=embed" '
            f'style="height:{h}px" referrerpolicy="no-referrer-when-downgrade" loading="eager"></iframe></div>')

# ---- JSON-LD builders (values ONLY from site_facts.json + card-verified facts;
# hours/prices unverified → openingHoursSpecification/priceRange omitted;
# no legalName suffix appears in any source → omitted)
def ld_entity(url):
    return {
        "@type": "Store", "@id": ORIGIN + "/#shop", "name": SITE,
        "image": f"{ORIGIN}/og.png", "url": url,
        "telephone": FACTS["phone_e164"], "email": EMAIL,
        "founder": {"@type": "Person", "name": "Elise Craig"},
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1,
                    "addressLocality": CITY, "addressRegion": STATE_FULL,
                    "postalCode": FACTS["zip"], "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
        "hasMap": f"https://www.google.com/maps/search/?api=1&query={MAPQ}",
        "sameAs": [FB],
    }

def ld_service(name, path, desc, area):
    return {"@context": "https://schema.org", "@type": "Service",
            "@id": ORIGIN + path + "#service", "name": name, "description": desc,
            "url": ORIGIN + path, "areaServed": area,
            "provider": {"@id": ORIGIN + "/#shop", "@type": "Store", "name": SITE, "url": ORIGIN + "/"}}

AREA = {"@type": "City", "name": CITY, "containedInPlace": {"@type": "State", "name": STATE_FULL}}

def ld_webpage(name, path, desc, entity=False, crumbs=None):
    o = {"@context": "https://schema.org", "@type": "WebPage",
         "@id": ORIGIN + path + "#webpage", "name": name, "description": desc,
         "url": ORIGIN + path, "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}}
    if entity:
        o["about"] = ld_entity(ORIGIN + path)
    if crumbs:
        o["breadcrumb"] = {"@id": ORIGIN + path + "#breadcrumb"}
    return o

def ld_crumbs(path, items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "@id": ORIGIN + path + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "@id": ORIGIN + "/visit#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def ld_graph(parts):
    return {"@context": "https://schema.org", "@graph": parts}

def faq_plain(items):
    return "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)

def bullets(items, cls="bullets"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# ==========================================================================
# HOME
# ==========================================================================
IC_BRUSH = '<svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><path d="M16 50 L38 28" stroke="#8A6317" stroke-width="6" stroke-linecap="round"/><path d="M38 22 L52 14 L56 22 L46 30 Z" fill="#E4C56B"/><path d="M46 20 q6 -8 12 -4" stroke="#C99A3A" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M12 54 l6 -6" stroke="#C0563C" stroke-width="4" stroke-linecap="round"/></svg>'
IC_KIT = '<svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="26" width="36" height="24" rx="4" fill="#C0563C"/><rect x="12" y="20" width="40" height="8" rx="3" fill="#8A6317"/><path d="M32 32 v12 M26 38 h12" stroke="#FAF5EA" stroke-width="3" stroke-linecap="round"/></svg>'
IC_TUBE = '<svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="26" y="12" width="12" height="26" rx="3" fill="#3E6B5C"/><rect x="29" y="7" width="6" height="6" fill="#8A6317"/><path d="M32 42 q10 5 0 12" stroke="#3E6B5C" stroke-width="3.4" fill="none" stroke-linecap="round"/><circle cx="47" cy="48" r="4" fill="#C99A3A"/></svg>'
IC_PIN = '<svg width="64" height="64" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 a7 7 0 0 1 7 7 c0 5 -7 13 -7 13 S5 14 5 9 a7 7 0 0 1 7 -7 Z" fill="#C0563C"/><circle cx="12" cy="9" r="2.6" fill="#FAF5EA"/></svg>'

MARK = '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" width="44" height="44" role="img" aria-label="The Gilded Sparrow emblem: a gilded sparrow on a dark disc"><circle cx="50" cy="50" r="46" fill="#26221C"/><path d="M32 52 L12 40 L18 52 L10 58 L32 62 Z" fill="#C99A3A"/><path d="M30 58 C28 44 40 34 54 34 C66 34 72 42 72 50 C72 60 62 68 50 68 C40 68 32 64 30 58 Z" fill="#E4C56B"/><path d="M38 50 Q50 42 62 50 Q54 58 42 56 Z" fill="#8A6317"/><circle cx="64" cy="42" r="11" fill="#E4C56B"/><path d="M74 38 L86 43 L74 48 Z" fill="#C99A3A"/><circle cx="66" cy="41" r="2.4" fill="#26221C"/></svg>'

heroart = """<svg viewBox="0 0 460 460" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<defs><radialGradient id="glow" cx="50%" cy="42%" r="60%"><stop offset="0%" stop-color="#F4E2BB"/><stop offset="100%" stop-color="#FAF5EA" stop-opacity="0"/></radialGradient></defs>
<circle cx="230" cy="215" r="205" fill="url(#glow)"/>
<circle cx="52" cy="66" r="6" fill="#C0563C"/><circle cx="408" cy="52" r="6" fill="#3E6B5C"/>
<circle cx="422" cy="252" r="4" fill="#C99A3A"/><circle cx="40" cy="212" r="4.5" fill="#C0563C"/>
<path d="M76 122 q10 -12 22 -4 q-6 14 -22 4 Z" fill="#3E6B5C"/>
<path d="M368 96 q10 -12 22 -4 q-6 14 -22 4 Z" fill="#C0563C"/>
<line x1="96" y1="352" x2="258" y2="322" stroke="#8A6317" stroke-width="14" stroke-linecap="round"/>
<line x1="258" y1="322" x2="280" y2="318" stroke="#B7AD97" stroke-width="17" stroke-linecap="butt"/>
<path d="M280 308 L322 313 L322 325 L280 330 Z" fill="#E4C56B"/>
<path d="M322 319 q30 -8 52 8 q16 12 36 4" stroke="#C99A3A" stroke-width="12" fill="none" stroke-linecap="round"/>
<polygon points="130,272 96,246 108,262 92,268 130,286" fill="#8A6317"/>
<path d="M132 278 L100 264" stroke="#E4C56B" stroke-width="4" stroke-linecap="round"/>
<path d="M128 276 C126 244 150 224 184 224 C214 224 232 242 232 262 C232 284 212 300 186 300 C152 300 132 292 128 276 Z" fill="#2A251E"/>
<path d="M140 262 Q172 240 206 258 Q184 282 152 276 Z" fill="#C99A3A"/>
<circle cx="214" cy="238" r="26" fill="#2A251E"/>
<path d="M236 232 L258 240 L236 248 Z" fill="#E4C56B"/>
<circle cx="220" cy="233" r="3.6" fill="#FAF5EA"/>
<path d="M206 216 q8 -14 22 -12" stroke="#C99A3A" stroke-width="4.5" fill="none" stroke-linecap="round"/>
<line x1="172" y1="298" x2="168" y2="326" stroke="#2A251E" stroke-width="5" stroke-linecap="round"/>
<line x1="196" y1="296" x2="192" y2="324" stroke="#2A251E" stroke-width="5" stroke-linecap="round"/>
<ellipse cx="200" cy="388" rx="150" ry="16" fill="#26221C" opacity="0.12"/>
</svg>"""

HOME = head(f"{SITE} — Walk-In Art Studio &amp; Premade Art Kits, {CITY} {STATE}", "/", DESC_HOME,
            ld_graph([
                ld_webpage(f"{SITE} — {CITY} {STATE}", "/", DESC_HOME, entity=True),
                ld_entity(ORIGIN + "/"),
                {"@context": "https://schema.org", "@type": "WebSite", "@id": ORIGIN + "/#website",
                 "name": SITE, "url": ORIGIN + "/",
                 "hasMap": f"https://www.google.com/maps/search/?api=1&query={MAPQ}",
                 "publisher": {"@id": ORIGIN + "/#shop"}},
                ld_crumbs("/", [(f"{SITE} — Home", ORIGIN + "/")]),
            ]), og=f"{SITE} — {CITY} {STATE}") + header("/") + f"""
<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="herotext">
      <p class="kick">974 W San Antonio St · New Braunfels, Texas · behind The ARTitude Cottage</p>
      <h1>Walk in.<br><em>Make something.</em></h1>
      <p class="herosub">The Gilded Sparrow is a walk-in art studio for kids and adults, opened November 14, 2026 on West San Antonio Street. Pick a premade art kit and make it at a studio table — or carry it home. The shop is run by Elise Craig, a retired art teacher who taught in Comal and New Braunfels classrooms.</p>
      <p class="chip">Walk-ins welcome · Premade art kits · For kids &amp; adults · Make it here or take it home</p>
      <div class="heract">
        <a class="btn big" href="/offerings">See what we make</a>
        <a class="btn ghost" href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">Get directions</a>
        <a class="btn gold" style="border-color:#26221C;color:#26221C" href="{TEL}">Call {PHONE}</a>
      </div>
    </div>
    <div class="heroart">{heroart}</div>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>

<section class="block">
  <div class="wrap">
    <p class="kick">Straight from the easel</p>
    <h2>What the studio holds</h2>
    <p class="lede">The Gilded Sparrow does two things: it is open to walk-ins who want to make art, and its shelves carry premade art kits — for kids and for adults. Here is the short version.</p>
    <div class="grid4">
      <div class="mcard">{IC_BRUSH}<h3><a href="/walk-in-art-new-braunfels">Walk-in art</a></h3><p>Drop by and make something at the studio — the shop is built for kids and adults both.</p></div>
      <div class="mcard">{IC_KIT}<h3><a href="/art-kits-new-braunfels">Premade art kits</a></h3><p>Pick a kit at the shop. Create from it at a studio table, or take it home.</p></div>
      <div class="mcard">{IC_TUBE}<h3><a href="/offerings">A teacher&rsquo;s shop</a></h3><p>Owner Elise Craig spent her career teaching art in Comal and New Braunfels schools.</p></div>
      <div class="mcard">{IC_PIN}<h3><a href="/visit">Find the door</a></h3><p>{ADDR1} — the studio sits behind The ARTitude Cottage, downtown.</p></div>
    </div>
  </div>
</section>

<section class="featband">
  <div class="wrap">
    <p class="kick">The short list, for the impatient</p>
    <h2>Open doors. Packed kits.</h2>
    <div class="offerlines">
      <div class="pi"><span class="pit">Walk-in art studio</span><span class="pim"><b>Kids &amp; adults</b><s>come as you are — it&rsquo;s a walk-in shop</s></span></div>
      <div class="pi"><span class="pit">Premade art kits</span><span class="pim"><b>Make here or take home</b><s>the owner&rsquo;s own description of how it works</s></span></div>
      <div class="pi"><span class="pit">The owner</span><span class="pim"><b>Elise Craig</b><s>retired art teacher — Comal ISD &amp; New Braunfels ISD</s></span></div>
      <div class="pi"><span class="pit">Opened</span><span class="pim"><b>November 14, 2026</b><s>behind The ARTitude Cottage, W San Antonio St</s></span></div>
      <div class="pi"><span class="pit">Hours &amp; prices</span><span class="pim"><b>At the easel</b><s>not published in print yet — call {PHONE}</s></span></div>
    </div>
    <p class="note">Hours, what&rsquo;s on the shelf and prices aren&rsquo;t published in print yet — <a href="{TEL}">call {PHONE}</a>.</p>
    <p class="note">More: <a href="/offerings">what we make</a> · <a href="/visit">visit &amp; directions</a> · <a href="/contact">say hello</a></p>
  </div>
</section>

<section class="block story">
  <div class="wrap storygrid">
    <div>
      <p class="kick">Behind The ARTitude Cottage</p>
      <h2>A retired art teacher opens a walk-in studio</h2>
      <p>The Gilded Sparrow opened on November 14, 2026 at 974 W San Antonio St — the studio space behind The ARTitude Cottage, in the middle of downtown New Braunfels. Its owner, Elise Craig, is a retired art teacher who spent her career in Comal and New Braunfels ISD classrooms.</p>
      <p>The model is exactly what it sounds like: people walk in and make art. The shop also stocks premade art kits, so a visit can be as planned or unplanned as the day allows.</p>
      <blockquote>&ldquo;People can create from the pre-made art kits in the studio or take them home.&rdquo;<cite>— Craig, the shop&rsquo;s owner, quoted by Community Impact on its opening, November 27, 2026</cite></blockquote>
      <p class="srcline">Sources: Community Impact (New Braunfels), 2026-11-27 · The Gilded Sparrow&rsquo;s own Facebook page.</p>
    </div>
    <aside aria-label="Key facts">
      <div class="chipcard"><span>Opened Nov 14, 2026</span>974 W San Antonio St — behind The ARTitude Cottage, downtown New Braunfels.</div>
      <div class="chipcard"><span>For kids &amp; adults</span>A walk-in studio serving kids and adults alike.</div>
      <div class="chipcard"><span>A career art teacher</span>Owner Elise Craig taught art in Comal and New Braunfels ISD classrooms before opening the shop.</div>
      <div class="chipcard"><span>Premade kits</span>Create from a kit at a studio table — or take it home and finish it there.</div>
    </aside>
  </div>
</section>

<section class="block alt find">
  <div class="wrap">
    <p class="kick">Find the studio</p>
    <h2>974 W San Antonio St, New Braunfels</h2>
    <div class="mapgrid">
      {MAPBLOCK("mhome", 420)}
      <aside class="infocards">
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 a7 7 0 0 1 7 7 c0 5 -7 13 -7 13 S5 14 5 9 a7 7 0 0 1 7 -7 Z" fill="#C0563C"/><circle cx="12" cy="9" r="2.6" fill="#FAF5EA"/></svg><span>Address</span>{ADDR1}, {CITYSTATEZIP}<p class="fineprint">Downtown New Braunfels — the studio sits behind The ARTitude Cottage on W San Antonio St.</p></div>
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3 h4 l2 5 -2.5 2 a12 12 0 0 0 4.5 4.5 L16 12 l5 2 v4 a2 2 0 0 1 -2 2 A16 16 0 0 1 4 5 a2 2 0 0 1 2 -2" fill="#3E6B5C"/></svg><span>Call before a trip</span><a href="{TEL}">{PHONE}</a><p class="fineprint">Hours aren&rsquo;t printed in public listings — one call gets you today&rsquo;s hours and what&rsquo;s on the shelf.</p></div>
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" fill="#8A6317"/><path d="M3 7 l9 6 9 -6" stroke="#FAF5EA" stroke-width="1.8" fill="none"/></svg><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a><p class="fineprint">The studio&rsquo;s own published inbox — or use the <a href="/contact">contact form</a>.</p></div>
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="#3E6B5C"/><path d="M12 7 q4 0 4 3.2 q0 3 -4 3 q-4 0 -4 -3 q0 -3.2 4 -3.2" fill="#FAF5EA"/><circle cx="12" cy="10.2" r="1.3" fill="#C0563C"/></svg><span>Where the shop posts</span><a href="{FB}" rel="noopener">Facebook</a><p class="fineprint">Updates and what&rsquo;s new get posted there first.</p></div>
      </aside>
    </div>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# OFFERINGS (hub)
# ==========================================================================
DESC_HUB = ("What The Gilded Sparrow makes: walk-in art sessions for kids and adults, and premade "
            "art kits you create from in the studio or take home — 974 W San Antonio St, "
            "New Braunfels, Texas.")
HUB = head(f"What We Make — {SITE}, {CITY} {STATE}", "/offerings", DESC_HUB,
           ld_graph([
               ld_webpage(f"What we make at {SITE}", "/offerings", DESC_HUB),
               {"@context": "https://schema.org", "@type": "ItemList", "@id": ORIGIN + "/offerings#list",
                "name": "What The Gilded Sparrow makes", "url": ORIGIN + "/offerings",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Walk-in art sessions",
                     "item": {"@id": ORIGIN + "/walk-in-art-new-braunfels#service"}},
                    {"@type": "ListItem", "position": 2, "name": "Premade art kits",
                     "item": {"@id": ORIGIN + "/art-kits-new-braunfels#service"}}]},
               ld_crumbs("/offerings", [("Home", ORIGIN + "/"), ("What we make", ORIGIN + "/offerings")]),
           ])) + header("/offerings") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">What we make · New Braunfels, Texas</p>
    <h1>Two ways to get your hands messy</h1>
    <p class="bandsub">The studio is open to walk-ins who want to make art, and its shelves are stocked with premade art kits — make them here or take them home. Both, for kids and for adults. The shop&rsquo;s <a href="{FB}" rel="noopener">Facebook page</a> carries updates as they happen.</p>
    <div class="heract"><a class="btn big" href="{TEL}">Call {PHONE}</a> <a class="btn ghost" href="/visit">Get directions</a></div>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap">
    <div class="offergrid">
      <div class="osec"><h2>{IC_BRUSH}Walk-in art sessions</h2>
        <ul class="dl">
          <li><b>Who it&rsquo;s for</b><em>Kids &amp; adults</em></li>
          <li><b>Style</b><em>Walk-in, per the shop&rsquo;s own description</em></li>
          <li><b>Where</b><em>{ADDR1}, behind The ARTitude Cottage</em></li>
        </ul>
        <p class="fineprint">Come as you are and make something while you&rsquo;re in the neighborhood. Full details: <a href="/walk-in-art-new-braunfels">walk-in art in New Braunfels</a>.</p>
      </div>
      <div class="osec"><h2>{IC_KIT}Premade art kits</h2>
        <ul class="dl">
          <li><b>What</b><em>Premade art kits, sold at the studio</em></li>
          <li><b>Where you make it</b><em>In the studio — or at home</em></li>
          <li><b>For</b><em>Kids &amp; adults</em></li>
        </ul>
        <p class="fineprint">Pick a kit off the shelf; the owner says people create from them at the studio or take them home. Full details: <a href="/art-kits-new-braunfels">premade art kits in New Braunfels</a>.</p>
      </div>
    </div>
    <p class="note">Hours and prices aren&rsquo;t published in the shop&rsquo;s public listings — call <a href="{TEL}">{PHONE}</a> or send a note through the <a href="/contact">contact form</a>. See the <a href="/visit">visit page</a>.</p>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# WALK-IN ART detail
# ==========================================================================
DESC_WI = ("Walk-in art sessions for kids and adults at The Gilded Sparrow — a walk-in art studio at "
           "974 W San Antonio St, New Braunfels, Texas, opened November 2026 by retired art teacher "
           "Elise Craig.")
WI = head(f"Walk-In Art Sessions — {SITE}, {CITY} {STATE}", "/walk-in-art-new-braunfels", DESC_WI,
          ld_graph([
              ld_service("Walk-in art sessions", "/walk-in-art-new-braunfels",
                         "Walk-in art sessions for kids and adults at 974 W San Antonio St, "
                         "New Braunfels, Texas — make art at the studio, or work from a premade kit "
                         "and take it home.", AREA),
              ld_webpage("Walk-in art at The Gilded Sparrow", "/walk-in-art-new-braunfels", DESC_WI),
              ld_crumbs("/walk-in-art-new-braunfels", [("Home", ORIGIN + "/"), ("What we make", ORIGIN + "/offerings"),
                        ("Walk-in art", ORIGIN + "/walk-in-art-new-braunfels")]),
          ])) + header("/walk-in-art-new-braunfels") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Walk-in art</p>
    <h1>No class sign-up.<br><em>Just walk in.</em></h1>
    <p class="bandsub">The Gilded Sparrow is a walk-in art studio for kids and adults — a shop you drop into the way you&rsquo;d drop into any store, except everyone leaves having made something.</p>
    <div class="heract"><a class="btn big" href="{TEL}">Call {PHONE}</a> <a class="btn ghost" href="/art-kits-new-braunfels">Premade kits</a></div>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap prose">
    <p><strong>Come as you are.</strong> The shop&rsquo;s own description calls it a walk-in art studio for kids and adults. Stop by on the way through downtown New Braunfels and make art while you&rsquo;re there.</p>
    <p><strong>Taught by someone who taught.</strong> The studio is owned by Elise Craig — a retired art teacher who previously worked in schools in the Comal and New Braunfels ISDs. The shop opened its doors on November 14, 2026.</p>
    <p><strong>Studio or takeaway.</strong> Prefer to work at your own pace, somewhere else? The shelves carry premade art kits — create from one at a studio table, or take it home. More on the <a href="/art-kits-new-braunfels">art kits page</a>.</p>
    <p><strong>Before you head over:</strong> the studio&rsquo;s hours aren&rsquo;t printed in its public listings — call <a href="{TEL}">{PHONE}</a> or check the shop&rsquo;s <a href="{FB}" rel="noopener">Facebook page</a>. The door is at {ADDR1}, behind The ARTitude Cottage — see <a href="/visit">visit &amp; directions</a>.</p>
    <div class="tags"><span class="tag">Walk-ins welcome</span><span class="tag">Kids &amp; adults</span><span class="tag">Behind The ARTitude Cottage</span><span class="tag">Downtown New Braunfels</span></div>
  </div>
</section>
<section class="block alt">
  <div class="wrap">
    <h2>Who it&rsquo;s for</h2>
    <div class="grid4">
      <div class="mcard">{IC_BRUSH}<h3>Come as you are</h3><p>It&rsquo;s a walk-in shop — people drop in and make art, kits included.</p></div>
      <div class="mcard">{IC_KIT}<h3>Kids &amp; grown-ups</h3><p>The studio serves kids and adults alike — art isn&rsquo;t a kids-only thing here.</p></div>
      <div class="mcard">{IC_TUBE}<h3>A teacher&rsquo;s eye</h3><p>Owner Elise Craig taught art in Comal and New Braunfels classrooms for years.</p></div>
      <div class="mcard">{IC_PIN}<h3>Right downtown</h3><p>{ADDR1} — behind The ARTitude Cottage, a walk from the square.</p></div>
    </div>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# ART KITS detail
# ==========================================================================
DESC_KITS = ("Premade art kits from The Gilded Sparrow — create from them in the studio or take "
             "them home. Sold at 974 W San Antonio St, New Braunfels, Texas, for kids and adults.")
KITS = head(f"Premade Art Kits — {SITE}, {CITY} {STATE}", "/art-kits-new-braunfels", DESC_KITS,
            ld_graph([
                ld_service("Premade art kits", "/art-kits-new-braunfels",
                           "Premade art kits sold at the studio — customers create from them at The "
                           "Gilded Sparrow or take them home. 974 W San Antonio St, New Braunfels, Texas.", AREA),
                ld_webpage("Premade art kits at The Gilded Sparrow", "/art-kits-new-braunfels", DESC_KITS),
                ld_crumbs("/art-kits-new-braunfels", [("Home", ORIGIN + "/"), ("What we make", ORIGIN + "/offerings"),
                          ("Premade art kits", ORIGIN + "/art-kits-new-braunfels")]),
            ])) + header("/art-kits-new-braunfels") + f"""
<main id="main">
<section class="pageband teal">
  <div class="wrap">
    <p class="kick">Premade art kits</p>
    <h1>Pick a kit.<br><em>Make it here — or take it home.</em></h1>
    <p class="bandsub">The shelves at The Gilded Sparrow carry premade art kits. The studio&rsquo;s owner says people create from them right there at the shop — or carry one out and finish it somewhere else.</p>
    <div class="heract"><a class="btn gold" href="{TEL}">Call {PHONE} about the shelf</a> <a class="btn" style="background:#FAF5EA;color:#26221C;border-color:#FAF5EA" href="/walk-in-art-new-braunfels">Walk-in sessions</a></div>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap prose">
    <p><strong>Premade means ready to go.</strong> The kits are made before you get there — you pick one off the shelf and start making. No gathering supplies, no deciding what a project needs.</p>
    <p><strong>The studio or your kitchen table.</strong> Quote from the shop&rsquo;s opening coverage: &ldquo;people can create from the pre-made art kits in the studio or take them home.&rdquo; Both work. Make it while you&rsquo;re out, or make it on a quiet evening.</p>
    <p><strong>For kids and adults.</strong> The shop is a walk-in studio for kids <em>and</em> adults, and the kits ride with that — a solo project, a rainy-afternoon plan, a gift you make instead of buy.</p>
    <p><strong>What&rsquo;s on the shelf, and what it costs:</strong> not published in the shop&rsquo;s listings yet — call <a href="{TEL}">{PHONE}</a> or ask through the <a href="/contact">contact form</a>. The shop posts updates on its <a href="{FB}" rel="noopener">Facebook page</a>.</p>
    <div class="tags"><span class="tag">Premade kits</span><span class="tag">Make in the studio</span><span class="tag">Or take it home</span><span class="tag">Kids &amp; adults</span></div>
  </div>
</section>
<section class="block alt">
  <div class="wrap">
    <h2>A kit is a good call when&hellip;</h2>
    <div class="grid4">
      <div class="mcard">{IC_KIT}<h3>The afternoon is unplanned</h3><p>Walk in, pick a kit, and leave with something you made.</p></div>
      <div class="mcard">{IC_BRUSH}<h3>You&rsquo;ll finish it at home</h3><p>Take the kit with you and create on your own schedule.</p></div>
      <div class="mcard">{IC_TUBE}<h3>It&rsquo;s a gift to make</h3><p>A made-by-you project beats a bought one — and the kit does the setup.</p></div>
      <div class="mcard">{IC_PIN}<h3>You&rsquo;re downtown anyway</h3><p>The shop sits behind The ARTitude Cottage on W San Antonio St — see <a href="/visit">the visit page</a>.</p></div>
    </div>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# VISIT
# ==========================================================================
FAQ = [
    ("Where is The Gilded Sparrow?",
     f"At {ADDR1} in {CITYSTATEZIP} — the studio space behind The ARTitude Cottage, downtown New Braunfels. <a href=\"https://www.google.com/maps/search/?api=1&amp;query={MAPQ}\" rel=\"noopener\">Directions on Google Maps</a>."),
    ("Do I need an appointment?",
     f"It&rsquo;s a walk-in studio — that&rsquo;s the shop&rsquo;s stated model. The hours aren&rsquo;t published in its public listings yet, so call <a href=\"{TEL}\">{PHONE}</a> before a trip, or check the shop&rsquo;s <a href=\"{FB}\" rel=\"noopener\">Facebook page</a>."),
    ("What can we make there?",
     "Walk-in art for kids and adults — and premade art kits: create from them in the studio or take them home."),
    ("Who owns the studio?",
     "Elise Craig, a retired art teacher who previously taught in Comal and New Braunfels ISD classrooms. The studio opened November 14, 2026."),
    ("What are the hours and prices?",
     f"Neither is published in the shop&rsquo;s public listings yet — call <a href=\"{TEL}\">{PHONE}</a> or watch the shop&rsquo;s Facebook page for updates."),
]
DESC_VISIT = (f"Visit The Gilded Sparrow at {ADDR1}, {CITYSTATEZIP}. Directions, phone "
              f"{PHONE}, and how the walk-in studio works.")
VI_BULLETS = bullets([
    "It&rsquo;s a walk-in studio for kids and adults — make art at the shop, or grab a premade kit and make it in the studio or at home.",
    "Hours aren&rsquo;t listed in the shop&rsquo;s public listings yet — call "
    f"<a href=\"{TEL}\">{PHONE}</a> or watch the shop&rsquo;s Facebook page before making the trip.",
    "Prices aren&rsquo;t published either — one call, and you&rsquo;ll know exactly what a visit costs.",
    "The shop opened November 14, 2026 — owned by Elise Craig, a retired Comal / New Braunfels ISD art teacher. Coverage: <a href='https://communityimpact.com/new-braunfels/business/art-studio-opens-in-new-braunfels/' rel='noopener'>Community Impact</a>.",
])
VISIT = head(f"Visit &amp; Directions — {SITE}, {CITY} {STATE}", "/visit", DESC_VISIT,
             ld_graph([
                 ld_webpage(f"Visit {SITE}", "/visit", DESC_VISIT),
                 ld_faq(FAQ),
                 ld_crumbs("/visit", [("Home", ORIGIN + "/"), ("Visit", ORIGIN + "/visit")]),
             ])) + header("/visit") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Visit</p>
    <h1>Find the studio behind The ARTitude Cottage</h1>
    <p class="bandsub">{ADDR1}, {CITYSTATEZIP} — opened November 14, 2026 in the space behind The ARTitude Cottage, downtown New Braunfels. Call <a href="{TEL}">{PHONE}</a> for today&rsquo;s hours.</p>
    <div class="heract"><a class="btn big" href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">Open in Maps</a> <a class="btn ghost" href="{TEL}">Call {PHONE}</a></div>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap">
    <div class="mapgrid">
      {MAPBLOCK("mvisit", 440)}
      <aside class="infocards">
        <div class="infocard"><span>Address</span><a href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">{ADDR1}, {CITYSTATEZIP}</a><p class="fineprint">Behind The ARTitude Cottage, downtown New Braunfels, Comal County, Texas.</p></div>
        <div class="infocard"><span>Phone</span><a href="{TEL}">{PHONE}</a><p class="fineprint">Hours aren&rsquo;t published in print — calling is the sure answer.</p></div>
        <div class="infocard"><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a><p class="fineprint">The inbox printed on the shop&rsquo;s Facebook page.</p></div>
        <div class="infocard"><span>Social</span><a href="{FB}" rel="noopener">Facebook</a><p class="fineprint">Updates and what&rsquo;s new get posted there first.</p></div>
      </aside>
    </div>
    <div class="wrap prose inset">
      <h2>Good to know before you go</h2>
      {VI_BULLETS}
    </div>
    <h2>Questions people ask</h2>
    {faq_plain(FAQ)}
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# CONTACT
# ==========================================================================
DESC_CONTACT = (f"Contact The Gilded Sparrow — {ADDR1}, {CITYSTATEZIP}. Call {PHONE} or send a "
                "message and the studio&rsquo;s inbox gets it.")
CONTACT = head(f"Contact — {SITE}, {CITY} {STATE}", "/contact", DESC_CONTACT,
               ld_graph([
                   ld_webpage(f"Contact {SITE}", "/contact", DESC_CONTACT),
                   ld_crumbs("/contact", [("Home", ORIGIN + "/"), ("Contact", ORIGIN + "/contact")]),
               ])) + header("/contact") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Contact</p>
    <h1>Say hello to the studio</h1>
    <p class="bandsub">Questions about kits, hours or a visit? A phone call is the fastest way — a message works too, and it lands in the shop&rsquo;s own inbox.</p>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap formgrid">
    <div>
      <h2>Drop a line</h2>
      <p>The message goes straight to the studio&rsquo;s inbox.</p>
      <form class="contact cform" method="post" action="/contact">
        <label>Your name *<input type="text" name="name" required autocomplete="name" maxlength="120"></label>
        <label>Phone<input type="tel" name="phone" autocomplete="tel" maxlength="40"></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" maxlength="160"></label>
        <label>Message *<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
        <div class="formfoot">
          <button class="btn big" type="submit">Send message</button>
          <p class="fineprint">We&rsquo;ll only use this to get back to you — see the <a href="/privacy">privacy policy</a>.</p>
        </div>
      </form>
    </div>
    <aside class="sidecards infocards" aria-label="Contact channels">
      <div class="infocard"><span>Call</span><a href="{TEL}">{PHONE}</a><p class="fineprint">For hours, what&rsquo;s on the shelf and prices.</p></div>
      <div class="infocard"><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a><p class="fineprint">The inbox printed on the shop&rsquo;s Facebook page.</p></div>
      <div class="infocard"><span>Visit</span><a href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">{ADDR1}, {CITYSTATEZIP}</a><p class="fineprint"><a href="/visit">Visit &amp; directions</a></p></div>
      <div class="infocard"><span>Social</span><a href="{FB}" rel="noopener">Facebook</a><p class="fineprint">Where updates get posted.</p></div>
    </aside>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# PRIVACY
# ==========================================================================
PRIVACY_SECTIONS = [
    ("What this site is", "This page is the web presence of <strong>" + SITE + "</strong> (" + ADDR1 + ", " + CITYSTATEZIP + "). It exists to tell people what the studio makes, where it is and how to reach it."),
    ("Information we collect", 'When you use the <a href="/contact">contact form</a>, you choose to send us your name, phone number, email address and message. We collect nothing else about you on this site — no accounts, no checkout, no sign-up pop-ups.'),
    ("Cookies and tracking", "This site sets <strong>no cookies of its own</strong> and runs <strong>no third-party analytics</strong>. There is no visitor counter. The directions map is an embed from Google Maps, which may set its own cookies once you interact with it; Google handles those under its own privacy policy."),
    ("How your information is used", 'Messages from the contact form go to <a href="mailto:' + EMAIL + '">' + EMAIL + "</a>, the studio&rsquo;s own email inbox, so the studio can answer you. We keep messages only as long as needed to reply and to serve you."),
    ("Who hosts this site", "Pages are served from Railway (railway.app), which hosts the site and keeps standard server logs. Contact messages are relayed by Brevo (brevo.com), which transmits the message email and keeps its own transmission logs. Both providers process data under their own privacy policies."),
    ("Your choices", "You can ask in writing for a copy of anything you sent us, or ask us to delete it — just reply to the email you sent. There are no marketing lists here: we only email back when you emailed first."),
    ("Questions?", f'Contact the studio: <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{TEL}">{PHONE}</a> · {ADDR1}, {CITYSTATEZIP}.'),
]
DESC_PRIVACY = (f"Privacy notice for the {SITE} website: no cookies of its own, no third-party "
                "analytics, contact messages go to the studio's inbox.")
PRIVACY = head(f"Privacy Policy — {SITE}, {CITY} {STATE}", "/privacy", DESC_PRIVACY,
               ld_graph([
                   {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + "/privacy#webpage",
                    "name": "Privacy Policy", "description": DESC_PRIVACY, "url": ORIGIN + "/privacy",
                    "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}},
                   ld_crumbs("/privacy", [("Home", ORIGIN + "/"), ("Privacy", ORIGIN + "/privacy")]),
               ])) + header("/privacy") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Privacy</p>
    <h1>Privacy policy</h1>
    <p class="bandsub">Plain language, short, and about this site only.</p>
  </div>
</section>
<div class="gildband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap prose">
    <p class="updatedline">Effective {TODAY}. Last updated {TODAY}.</p>
""" + "".join(f"    <h2>{t}</h2>\n    <p>{b}</p>\n" for t, b in PRIVACY_SECTIONS) + """  </div>
</section>
</main>
""" + FOOTER(noline=True)

# ==========================================================================
# THANKS + 404 (utility: robots noindex in head + X-Robots-Tag at the server)
# ==========================================================================
THANKS = head("Message sent — The Gilded Sparrow", "/thanks",
              "Thanks — your message is on its way to The Gilded Sparrow&rsquo;s inbox in New Braunfels, Texas.") + header("") + f"""
<main id="main">
<section class="block center">
  <div class="wrap narrow">
    <svg width="92" height="92" viewBox="0 0 100 100" role="img" aria-label="Paintbrush icon"><circle cx="50" cy="50" r="46" fill="#3E6B5C"/><path d="M22 74 L52 44" stroke="#FAF5EA" stroke-width="7" stroke-linecap="round"/><path d="M52 36 L70 26 L75 34 L62 44 Z" fill="#E4C56B"/><path d="M62 32 q7 -9 14 -5" stroke="#C99A3A" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>
    <h1>Message sent</h1>
    <p>Thanks — it&rsquo;s on its way to the studio&rsquo;s inbox. If it&rsquo;s urgent, call <a href="{TEL}">{PHONE}</a>.</p>
    <div class="heract centeract">
      <a class="btn ghost" href="/">Back to home</a>
      <a class="btn ghost" href="/visit">Visit &amp; directions</a>
      <a class="btn" href="/offerings">See what we make</a>
    </div>
  </div>
</section>
</main>
""" + FOOTER(noline=True)

NOTFOUND = head("Page not found — The Gilded Sparrow", "/404",
                "That page isn&rsquo;t here — try what we make, directions or the contact page at The Gilded Sparrow in New Braunfels, Texas.") + header("") + f"""
<main id="main">
<section class="block center">
  <div class="wrap narrow">
    <svg width="92" height="92" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46" fill="#C0563C"/><circle cx="50" cy="44" r="22" fill="#E4C56B"/><path d="M38 34 L50 30 L62 34" stroke="#26221C" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="43" cy="44" r="3" fill="#26221C"/><circle cx="57" cy="44" r="3" fill="#26221C"/><path d="M40 56 q10 8 20 0" stroke="#26221C" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M30 74 h40" stroke="#FAF5EA" stroke-width="4" stroke-linecap="round" stroke-dasharray="7 6"/></svg>
    <h1>That door doesn&rsquo;t open here</h1>
    <p>The page you asked for doesn&rsquo;t exist. These ones do:</p>
    <div class="heract centeract">
      <a class="btn ghost" href="/">Home</a>
      <a class="btn ghost" href="/offerings">What we make</a>
      <a class="btn ghost" href="/visit">Visit &amp; directions</a>
      <a class="btn" href="/contact">Contact</a>
    </div>
  </div>
</section>
</main>
""" + FOOTER(noline=True)

# ==========================================================================
# Write
# ==========================================================================
PAGES = {"/": "index.html", "/offerings": "offerings.html", "/walk-in-art-new-braunfels": "walk-in-art-new-braunfels.html",
         "/art-kits-new-braunfels": "art-kits-new-braunfels.html", "/visit": "visit.html",
         "/contact": "contact.html", "/privacy": "privacy.html", "/thanks": "thanks.html", "/404": "404.html"}
DOCS = {"/": HOME, "/offerings": HUB, "/walk-in-art-new-braunfels": WI, "/art-kits-new-braunfels": KITS,
        "/visit": VISIT, "/contact": CONTACT, "/privacy": PRIVACY, "/thanks": THANKS, "/404": NOTFOUND}
pubdir = os.path.join(HERE, "public")
os.makedirs(pubdir, exist_ok=True)
for path, fname in PAGES.items():
    open(os.path.join(pubdir, fname), "w", encoding="utf-8").write(DOCS[path])
    print(f"wrote {fname} ({len(DOCS[path].encode('utf-8'))/1024:.1f} KB)")

sitemap = ("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
           + "".join(f"<url><loc>{ORIGIN}{p}</loc><changefreq>monthly</changefreq><priority>1.0</priority></url>\n"
                     for p in ["/", "/offerings", "/walk-in-art-new-braunfels", "/art-kits-new-braunfels", "/visit", "/contact", "/privacy"])
           + "</urlset>\n")
open(os.path.join(pubdir, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
print("wrote sitemap.xml")
open(os.path.join(pubdir, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nDisallow: /thanks\nDisallow: /404\n\nSitemap: " + ORIGIN + "/sitemap.xml\n")
print("wrote robots.txt")
import hashlib
px = os.path.join(pubdir, "pixel.gif")
assert hashlib.sha256(open(px, "rb").read()).hexdigest() == \
    "693d949d8c3fdc7fd4ace7c340b5f177a9f0c5be7bafee8bc93a7d88b7523d75", "pixel.gif wrong bytes"
print("pixel.gif canonical bytes OK")
