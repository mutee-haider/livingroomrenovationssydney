#!/usr/bin/env python3
"""Static site builder for Living Room Renovations Sydney.

Wraps each page body in src/pages/ with the shared <head>, header and footer,
fills the shared blocks (service cards, quote form, areas list) and writes the
finished HTML to the page's clean-URL folder (for example about-us/index.html).

Run from the repo root:  python3 tools/build.py
Every page ends with the same quote form (the contact page holds it in its own layout).
"""
import json, os, re, html, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    return css.replace(";}", "}").strip()

_css = open(os.path.join(ROOT, "assets/css/styles.css"), encoding="utf-8").read()
_min = minify_css(_css)
open(os.path.join(ROOT, "assets/css/styles.min.css"), "w", encoding="utf-8").write(_min + "\n")
CSS_V = hashlib.md5(_min.encode()).hexdigest()[:8]
JS_V = hashlib.md5(open(os.path.join(ROOT, "assets/js/main.js"), "rb").read()).hexdigest()[:8]
SITE = "https://livingroomrenovationssydney.com"
BRAND = "Living Room Renovations Sydney"
EMAIL = "livingroomrenovationssydney@gmail.com"
OFFICE = {"locality": "Edmondson Park", "region": "NSW", "postcode": "2174"}
WEB3FORMS_KEY = "09a7cda7-7405-4512-9a2c-3ec4fdf5c300"  # paste the Web3Forms access key here (free key emailed from web3forms.com)
FORM_ACTION = "https://api.web3forms.com/submit"  # Web3Forms emails each enquiry to the business inbox
CTA_URL = "#quote-form"  # every page carries the quote form, so CTAs jump to it on the same page

NAV = [("Home", "/"), ("Projects", "/projects/"), ("Services", "/services/"),
       ("Locations", "/locations/"), ("About", "/about-us/"), ("Blog", "/blog/")]

# (slug, name, short line, category, image file or None)
SERVICES = [
 ("open-plan-living-renovation", "Open-Plan Living Renovation", "Join living, dining and kitchen into one bright space, with the engineering and approvals handled.", "Layout and space", "open-plan-living-renovation-luxury-01.webp"),
 ("dining-room-renovations", "Dining Room Renovations", "Separate dining rooms updated with new flooring, lighting, built-in storage and finishes.", "Layout and space", "dining-room-renovations-luxury-02.webp"),
 ("living-room-extension", "Living Room Extension", "Add floor area with a rear or side living extension designed around how your family lives.", "Layout and space", "living-room-extension-luxury-01.webp"),
 ("garage-to-living-room-conversion", "Garage-to-Living Room Conversion", "Turn an under-used garage into a finished, insulated living room or retreat.", "Layout and space", None),
 ("living-room-interior-design", "Living Room Interior Design", "Space planning, colour, materials and lighting plans before a single trade arrives.", "Layout and space", "living-room-interior-design-luxury-01.webp"),
 ("living-room-ceiling-renovation", "Living Room Ceiling Renovation", "New ceilings, bulkheads, coffers and cornices that change how the whole room feels.", "Walls and ceilings", "living-room-ceiling-renovation-luxury-01.webp"),
 ("living-room-popcorn-ceiling-removal", "Popcorn Ceiling Removal", "Textured ceilings tested, removed safely and finished smooth.", "Walls and ceilings", None),
 ("living-room-plastering", "Living Room Plastering", "Cracks, cornices and tired walls repaired or re-sheeted to a paint-ready finish.", "Walls and ceilings", "living-room-plastering-luxury-01.webp"),
 ("living-room-painting", "Living Room Painting", "Walls, ceilings and trims prepared properly and finished in colours that suit the light.", "Walls and ceilings", "living-room-painting-luxury-01.webp"),
 ("living-room-feature-wall-installation", "Feature Wall Installation", "VJ panelling, timber battens, stone or limewash walls that give the room a focal point.", "Walls and ceilings", "living-room-feature-wall-installation-luxury-01.webp"),
 ("living-room-tv-media-wall-installation", "TV and Media Wall Installation", "A built-in media wall with hidden cables, ventilation and integrated lighting.", "Joinery and features", None),
 ("living-room-custom-cabinetry", "Custom Cabinetry", "Made-to-measure storage, shelving and window seats in two-pack, veneer or timber.", "Joinery and features", "living-room-custom-cabinetry-luxury-01.webp"),
 ("living-room-fireplace-renovation", "Fireplace Renovation", "Restored period fireplaces, new surrounds and gas or electric feature fireplaces.", "Joinery and features", "living-room-fireplace-renovation-luxury-01.webp"),
 ("living-room-flooring-installation", "Flooring Installation", "Engineered timber, hybrid, laminate and tiles laid on a properly prepared subfloor.", "Floors and comfort", "living-room-flooring-installation-luxury-01.webp"),
 ("living-room-floor-sanding-polishing", "Floor Sanding and Polishing", "Original boards sanded, repaired and coated, often for far less than new timber.", "Floors and comfort", "living-room-floor-sanding-polishing-luxury-01.webp"),
 ("living-room-underfloor-heating", "Underfloor Heating", "Electric or hydronic heating under timber or tiles for even winter warmth.", "Floors and comfort", "living-room-underfloor-heating-luxury-01.webp"),
 ("living-room-air-conditioning-installation", "Air Conditioning Installation", "Split or ducted systems placed for comfort, quiet running and a clean look.", "Floors and comfort", None),
 ("living-room-lighting-installation", "Lighting Installation", "Layered downlights, pendants, wall lights and LED strips on dimmers.", "Light, windows and doors", "living-room-lighting-installation-luxury-01.webp"),
 ("living-room-skylight-installation", "Skylight Installation", "Skylights and roof windows that bring daylight into the darkest living rooms.", "Light, windows and doors", None),
 ("living-room-window-replacement", "Window Replacement", "Double-glazed, timber or aluminium windows for light, warmth and less street noise.", "Light, windows and doors", "living-room-window-replacement-luxury-01.webp"),
 ("living-room-door-replacement", "Door Replacement", "Sliding, French and bi-fold doors that open the living room to the garden or deck.", "Light, windows and doors", "living-room-door-replacement-luxury-01.webp"),
 ("living-room-curtains-blinds-shutters", "Curtains, Blinds and Shutters", "Plantation shutters, sheers and motorised blinds for privacy, glare and style.", "Light, windows and doors", "living-room-curtains-blinds-shutters-luxury-01.webp"),
 ("apartment-living-room-renovations", "Apartment and Strata Living Room Renovations", "Strata approvals, acoustic flooring, lift bookings and building rules handled for you.", "Property type and repairs", "apartment-living-room-renovations-luxury-01.webp"),
 ("heritage-living-room-restorations", "Heritage and Period Living Room Restorations", "Terraces, Federation homes and bungalows restored with their character kept.", "Property type and repairs", "heritage-living-room-restorations-luxury-01.webp"),
 ("living-room-water-damage-restoration", "Water Damage Restoration", "Ceilings, walls and floors rebuilt properly after leaks, storms or burst pipes.", "Property type and repairs", "living-room-water-damage-restoration-luxury-01.webp"),
]
REGIONS = [
 ("western-sydney", "Western Sydney", [("parramatta", "Parramatta"), ("blacktown", "Blacktown"), ("penrith", "Penrith"), ("merrylands", "Merrylands")]),
 ("south-west-sydney", "South West Sydney", [("liverpool", "Liverpool"), ("edmondson-park", "Edmondson Park"), ("campbelltown", "Campbelltown"), ("camden", "Camden"), ("fairfield", "Fairfield"), ("casula", "Casula"), ("prestons", "Prestons"), ("moorebank", "Moorebank"), ("oran-park", "Oran Park"), ("leppington", "Leppington"), ("austral", "Austral"), ("ingleburn", "Ingleburn"), ("narellan", "Narellan")]),
 ("hills-district", "Hills District", [("castle-hill", "Castle Hill")]),
 ("sydney-cbd-and-city", "Sydney CBD and City", [("sydney-cbd", "Sydney CBD")]),
 ("inner-west", "Inner West", [("marrickville", "Marrickville")]),
 ("eastern-suburbs", "Eastern Suburbs", [("randwick", "Randwick")]),
 ("north-shore", "North Shore", [("chatswood", "Chatswood"), ("hornsby", "Hornsby"), ("ryde", "Ryde")]),
 ("northern-beaches", "Northern Beaches", [("manly", "Manly")]),
 ("canterbury-bankstown", "Canterbury-Bankstown", [("bankstown", "Bankstown")]),
 ("st-george-and-sutherland-shire", "St George and Sutherland Shire", [("hurstville", "Hurstville"), ("rockdale", "Rockdale"), ("sutherland", "Sutherland")]),
]
# One or two lines of local context per region, shown on the Locations page.
# A region added to REGIONS without a note still appears, with its suburbs only.
REGION_NOTES = {
 "western-sydney": "Brick-veneer family homes sit alongside fast-growing apartment areas around Parramatta. Summer heat is the big local factor, so insulation, glazing and air conditioning often join the living room plan.",
 "south-west-sydney": "Our home base. New estates around Oran Park, Leppington, Edmondson Park and Austral sit beside older brick homes in Liverpool, Fairfield and Campbelltown. Newer homes often have two living areas, so the work is usually lighting, joinery and flow to the alfresco rather than layout.",
 "hills-district": "Large family homes with formal and casual living areas. Some streets back onto bushland, so new windows and doors may need to meet a bushfire attack level.",
 "sydney-cbd-and-city": "Mostly apartments and terraces. Strata approval, lift bookings, loading docks and acoustic flooring rules shape nearly every living room job here.",
 "inner-west": "Victorian and Federation terraces, many inside heritage conservation areas. Expect narrow access, original cornices and fireplaces worth keeping, and aircraft noise in suburbs closer to the airport.",
 "eastern-suburbs": "A dense mix of units, semis and character homes near the coast. Strata rules, tight parking and salt air all affect how we plan and what we specify.",
 "north-shore": "Federation and interwar homes, high-rise living around Chatswood and Ryde, and bushland edges around Hornsby. One region, three very different kinds of living room.",
 "northern-beaches": "Coastal houses and apartments where indoor-outdoor flow, humidity and salt air guide the choice of floors, doors and hardware.",
 "canterbury-bankstown": "Plenty of post-war brick and fibro houses. In homes built or renovated before 1990, suspect sheeting and ceilings are tested for asbestos before any work starts.",
 "st-george-and-sutherland-shire": "Apartments around Hurstville and Rockdale, family homes across the Shire. Parts of Rockdale sit near Sydney Airport flight paths, and parts of the Shire border bushland.",
}
BUDGETS = ["$6,000+", "$15,000+", "$20,000+", "$35,000+", "$50,000+", "$100,000+"]

# Pages built now: (url, source file, title, description, schema type, breadcrumb name)
PAGES = [
 ("/", "home.html",
  "Living Room Renovation Sydney | Luxury to Budget Renovations",
  "Living room renovations Sydney wide, from $6,000 refreshes to $100,000+ luxury and open-plan builds. NSW licensed team. Discuss your project today.",
  "WebPage", "Home"),
 ("/services/", "services.html",
  "Our Living Room Services | Living Room Renovations Sydney",
  "Every living room service under one team: open-plan, ceilings, plastering, joinery, media walls, flooring, lighting, fireplaces, windows and more across Sydney.",
  "CollectionPage", "Services"),
 ("/projects/", "projects.html",
  "Living Room Renovation Projects Sydney | Before and After",
  "Before and after living room renovation projects in Sydney: period lounges, open-plan conversions, new floors, fireplaces, lighting and repairs.",
  "CollectionPage", "Projects"),
 ("/about-us/", "about-us.html",
  "About Us | Living Room Renovations Sydney, Edmondson Park",
  "Meet Living Room Renovations Sydney: an NSW licensed renovation team with head office in Edmondson Park, renovating living rooms across Sydney.",
  "AboutPage", "About Us"),
 ("/contact-us/", "contact-us.html",
  "Get a Living Room Renovation Quote Sydney | Contact Us",
  "Get your living room renovation quote in Sydney. Choose your service and budget, tell us about your room, and we'll reply by email to book a site visit.",
  "ContactPage", "Contact Us"),
 ("/blog/", "blog.html",
  "Living Room Renovation Blog | Guides for Sydney Homeowners",
  "Practical guides for Sydney homeowners: renovation timelines, NSW approvals, strata rules, flooring choices, lighting design, quotes and contracts.",
  "CollectionPage", "Blog"),
 ("/privacy-policy/", "privacy-policy.html",
  "Privacy Policy | Living Room Renovations Sydney",
  "How Living Room Renovations Sydney collects, uses, stores and protects the information you send through our quote form and email.",
  "WebPage", "Privacy Policy"),
 ("/locations/", "locations.html",
  "Living Room Renovation Service Areas | Suburbs We Serve",
  "Our living room renovation service areas: 10 Sydney regions and 29 suburbs, Edmondson Park to Manly. See the areas we serve and book a free site visit.",
  "CollectionPage", "Locations"),
 ("/terms/", "terms.html",
  "Website Terms of Use | Living Room Renovations Sydney",
  "The terms for using the Living Room Renovations Sydney website: general information, indicative prices, quotes and contracts, and your consumer rights.",
  "WebPage", "Website Terms"),
]

# Service pages built so far: (slug, title, description). Source file: src/pages/services/{slug}.html
SERVICE_PAGES = [
 ("open-plan-living-renovation",
  "Open Plan Living Renovation Sydney | Open Plan Living Rooms",
  "Open plan living renovation in Sydney, from load bearing wall removal to living and dining room renovations. One licensed team, one itemised quote."),
 ("living-room-extension",
  "Living Room Extension Sydney | Rear & Family Room Extensions",
  "Living room extension in Sydney: rear living and family room extensions designed, approved and built by one team. Costs, CDC vs DA, timelines. Free quote."),
 ("garage-to-living-room-conversion",
  "Garage to Living Room Conversion Sydney | Garage Conversions",
  "Garage to living room conversion in Sydney with garage conversion approval in NSW handled: slab, insulation, windows and finishes. Get a free quote."),
 ("living-room-ceiling-renovation",
  "Living Room Ceiling Renovation Sydney | Ceiling Replacement",
  "Living room ceiling renovation in Sydney: sagging ceiling replacement, cornices, bulkheads and coffered ceilings, with replacement cost guidance. Free quote."),
 ("living-room-popcorn-ceiling-removal",
  "Popcorn Ceiling Removal Sydney | Textured Ceiling Removal",
  "Popcorn ceiling removal in Sydney with asbestos testing first, then safe removal, a smooth plaster finish and paint. Stipple ceilings too. Free quote."),
 ("living-room-plastering",
  "Living Room Plastering Sydney | Plaster & Cornice Repair",
  "Living room plastering in Sydney: patching cracks, plaster and cornice repair, wall relining and Level 5 finishes, with cost guidance. Free quote."),
 ("living-room-painting",
  "Living Room Painting Sydney | Interior & Ceiling Painting",
  "Living room painting in Sydney: walls, ceilings and trims prepared properly, colour selection help and clear living room painting prices. Free quote."),
 ("living-room-feature-wall-installation",
  "Feature Wall Installation Sydney | VJ Panelling & Slat Walls",
  "Feature wall installation in Sydney: VJ panelling, timber slat walls and stone or tile feature walls, plus living room feature wall ideas and costs."),
 ("living-room-tv-media-wall-installation",
  "TV Media Wall Installation Sydney | Media Walls & TV Units",
  "TV media wall installation in Sydney: built-in TV walls, hidden cables, wall mounting and TV units, with licensed wiring and cost guide. Free quote."),
 ("living-room-custom-cabinetry",
  "Custom Cabinetry Sydney | Living Room Joinery & Shelving",
  "Custom cabinetry in Sydney: living room joinery, built-in shelving, alcove cupboards and window seats, made to measure in E0 board. Cost guide and free quote."),
 ("living-room-flooring-installation",
  "Flooring Installation Sydney | Timber & Hybrid Installers",
  "Flooring installation in Sydney: timber flooring installation, hybrid, laminate and floor tiling on a properly prepared subfloor. 2026 prices, free quote."),
 ("living-room-floor-sanding-polishing",
  "Floor Sanding & Polishing Sydney | Timber Floor Restoration",
  "Floor sanding and polishing in Sydney: timber floor sanding, floorboard restoration, staining and low-dust coatings, with 2026 prices. Get a free quote."),
 ("living-room-lighting-installation",
  "Living Room Lighting Installation Sydney | LED Downlights",
  "Living room lighting installation in Sydney: LED downlight installation, pendant lighting, LED strips and dimmers by licensed electricians. Free quote."),
 ("living-room-fireplace-renovation",
  "Fireplace Renovation Sydney | Gas Fireplaces & Makeovers",
  "Fireplace renovation in Sydney: fireplace makeovers, gas fireplace installation, feature fireplace surrounds, electric fires and removal. Free quote."),
 ("living-room-door-replacement",
  "Door Replacement Sydney | Sliding, French & Bi-Fold Doors",
  "Door replacement in Sydney: sliding door replacement, French doors and bi-fold doors for living rooms, widened doorways and 2026 prices. Get a free quote."),
 ("living-room-window-replacement",
  "Window Replacement Sydney | Double Glazed Windows",
  "Window replacement in Sydney: double glazed windows, aluminium and timber replacement windows for living rooms, NSW rules and 2026 prices. Free quote."),
 ("living-room-skylight-installation",
  "Skylight Installation Sydney | Skylights & Roof Windows",
  "Skylight installation in Sydney: living room skylights, roof windows and solar tubes, with heat control, approvals and 2026 skylight costs. Free quote."),
 ("living-room-curtains-blinds-shutters",
  "Curtains, Blinds & Shutters Sydney | Plantation Shutters",
  "Curtains, blinds and shutters in Sydney: plantation shutters, sheer curtains, roller and motorised blinds for living rooms, with 2026 prices. Free quote."),
 ("living-room-air-conditioning-installation",
  "Air Conditioning Installation Sydney | Split & Ducted",
  "Living room air conditioning installation in Sydney: split system and ducted reverse cycle air con, sizing, NSW discounts and 2026 prices. Free quote."),
 ("living-room-underfloor-heating",
  "Underfloor Heating Sydney | Electric & Hydronic Systems",
  "Underfloor heating in Sydney: electric and hydronic underfloor heating under tiles and timber, with 2026 costs, running costs and licensed installers."),
 ("dining-room-renovations",
  "Dining Room Renovations Sydney | Dining Room Design & Build",
  "Dining room renovations in Sydney: built-in buffets, banquettes, lighting, flooring and wall finishes, with 2026 costs and NSW rules. Get a free quote."),
 ("living-room-interior-design",
  "Living Room Interior Design Sydney | Design & Renovation",
  "Living room interior design in Sydney: space planning, colour, materials, lighting and joinery plans, with 2026 designer fees and one team to build it."),
 ("living-room-water-damage-restoration",
  "Water Damage Restoration Sydney | Ceiling & Floor Repairs",
  "Water damage restoration in Sydney: water damaged ceilings, walls and floors repaired after leaks, storms and burst pipes, with mould and insurance help."),
 ("apartment-living-room-renovations",
  "Apartment Living Room Renovations Sydney | Strata Experts",
  "Apartment living room renovations in Sydney: strata approvals, acoustic flooring, lift bookings and building rules handled, with 2026 costs. Free quote."),
 ("heritage-living-room-restorations",
  "Heritage Living Room Renovations Sydney | Period Restoration",
  "Heritage living room renovations in Sydney: Federation, Victorian and terrace interiors restored, with cornices, fireplaces and council rules covered."),
]
NEW_SERVICE_PAGES = {"living-room-flooring-installation", "living-room-floor-sanding-polishing", "living-room-lighting-installation", "living-room-fireplace-renovation", "living-room-door-replacement"}
_svc_names = {s[0]: s[1] for s in SERVICES}
for _slug, _t, _d in SERVICE_PAGES:
    PAGES.append(("/services/" + _slug + "/", "services/" + _slug + ".html", _t, _d, "WebPage", _svc_names[_slug]))

# Blog posts built so far: (slug, title, description, breadcrumb, published). Source file: src/pages/blog/{slug}.html
BLOG_POSTS = [
 ("living-room-renovation-timeline",
  "Living Room Renovation Timeline Australia: Stages & Steps",
  "Living room renovation timeline: refreshes take 2-5 days on site, upgrades 1-3 weeks, structural work 4-10 weeks plus approvals. See every stage.",
  "Living Room Renovation Timeline", "2026-12-25"),
 ("cosmetic-vs-full-living-room-renovation",
  "Cosmetic vs Full Living Room Renovation: How to Choose",
  "Cosmetic vs full living room renovation: what each includes, timelines, approvals, budgets and the checks that show which one your Sydney room needs.",
  "Cosmetic vs Full Living Room Renovation", "2026-12-29"),
]
BLOG_META = {"/blog/" + b[0] + "/": b for b in BLOG_POSTS}
for _slug, _t, _d, _c, _pub in BLOG_POSTS:
    PAGES.append(("/blog/" + _slug + "/", "blog/" + _slug + ".html", _t, _d, "WebPage", _c))

# Served by the host for any missing URL. Built with absolute paths, noindex, and kept out of the sitemap.
ERROR_PAGE = ("/404.html", "404.html", "Page Not Found | Living Room Renovations Sydney",
              "Sorry, this page isn't here. Find living room renovation services, areas we serve and our quote form.", "WebPage", "Page not found")

# Last real content change for each page in the sitemap (pages not listed use DEFAULT_LASTMOD).
DEFAULT_LASTMOD = "2026-12-21"
LASTMOD = {"/services/": "2026-12-25", "/locations/": "2026-12-25", "/terms/": "2026-12-25"}
# Pages given new content or new contextual links on 28 Dec 2026 (the five new service pages and the live pages that now link to them)
UPDATED_2026_12_28 = NEW_SERVICE_PAGES | {"open-plan-living-renovation", "garage-to-living-room-conversion", "living-room-ceiling-renovation", "living-room-feature-wall-installation", "living-room-tv-media-wall-installation", "living-room-custom-cabinetry"}
LASTMOD.update({"/services/" + s[0] + "/": ("2026-12-28" if s[0] in UPDATED_2026_12_28 else "2026-12-25") for s in SERVICE_PAGES})
LASTMOD["/services/"] = "2026-12-28"
# Pages given new content or new contextual links on 29 Dec 2026
UPDATED_2026_12_29 = {"living-room-window-replacement", "living-room-skylight-installation", "living-room-curtains-blinds-shutters", "living-room-air-conditioning-installation", "living-room-underfloor-heating",
                      "living-room-door-replacement", "garage-to-living-room-conversion", "living-room-extension", "living-room-lighting-installation", "living-room-flooring-installation", "living-room-fireplace-renovation", "living-room-ceiling-renovation"}
LASTMOD.update({"/services/" + s + "/": "2026-12-29" for s in UPDATED_2026_12_29})
LASTMOD["/services/"] = "2026-12-29"
UPDATED_2026_12_29B = {"dining-room-renovations", "living-room-interior-design", "living-room-water-damage-restoration", "apartment-living-room-renovations", "heritage-living-room-restorations"}
LASTMOD.update({"/services/" + s + "/": "2026-12-29" for s in UPDATED_2026_12_29B})
LASTMOD.update({"/blog/" + b[0] + "/": b[4] for b in BLOG_POSTS})

def img(prefix, path):
    return prefix + "assets/images/" + path

def service_cards(prefix, featured_only=False):
    out = []
    items = [s for s in SERVICES if s[4]] if featured_only else SERVICES
    for slug, name, line, cat, image in items:
        if image:
            pic = f'<img src="{img(prefix, "services/" + slug + "/" + image)}" alt="{html.escape(name)} by Living Room Renovations Sydney" width="1536" height="1024" loading="lazy" decoding="async">'
        else:
            pic = f'<div class="no-img" aria-hidden="true">{name[0]}</div>'
        out.append(f'<a class="card svc-card" href="/services/{slug}/">{pic}<div class="body"><h3>{name}</h3><p>{line}</p><span class="more">Explore {name.lower()}</span></div></a>')
    return "\n".join(out)

def services_by_category(prefix):
    cats = []
    for s in SERVICES:
        if s[3] not in cats: cats.append(s[3])
    out = []
    for c in cats:
        cards = []
        for slug, name, line, cat, image in SERVICES:
            if cat != c: continue
            if image:
                pic = f'<img src="{img(prefix, "services/" + slug + "/" + image)}" alt="{html.escape(name)} in a Sydney living room" width="1536" height="1024" loading="lazy" decoding="async">'
            else:
                pic = f'<div class="no-img" aria-hidden="true">{name[0]}</div>'
            cards.append(f'<a class="card svc-card" href="/services/{slug}/">{pic}<div class="body"><h3>{name}</h3><p>{line}</p><span class="more">View service</span></div></a>')
        cid = re.sub(r"[^a-z]+", "-", c.lower()).strip("-")
        out.append(f'<h2 id="{cid}">{c}</h2>\n<div class="cards">\n' + "\n".join(cards) + "\n</div>")
    return '\n<div class="spacer" style="height:3rem"></div>\n'.join(out)

def areas_block():
    out = []
    for slug, name, subs in REGIONS:
        links = ", ".join(f'<a href="/locations/sydney/{s}/">{n}</a>' for s, n in subs)
        out.append(f'<div class="area"><h3><a href="/locations/sydney/{slug}/">{name}</a></h3><p>{links}</p></div>')
    return '<div class="areas">' + "\n".join(out) + "</div>"

def related_cards(prefix, slugs):
    """Cards for related live service pages, using the same look as the services hub."""
    by = {s[0]: s for s in SERVICES}
    out = []
    for slug in [x.strip() for x in slugs.split(",") if x.strip()]:
        _, name, line, cat, image = by[slug]
        if image:
            pic = f'<img src="{img(prefix, "services/" + slug + "/" + image)}" alt="{html.escape(name)} in a Sydney living room" width="1536" height="1024" loading="lazy" decoding="async">'
        else:
            pic = f'<div class="no-img" aria-hidden="true">{name[0]}</div>'
        out.append(f'<a class="card svc-card" href="/services/{slug}/">{pic}<div class="body"><h3>{name}</h3><p>{line}</p><span class="more">View service</span></div></a>')
    return '<div class="cards">' + "\n".join(out) + "</div>"

def area_guide():
    """Region cards for the Locations page: region link, local note and suburb links, all driven by REGIONS."""
    out = []
    for slug, name, subs in REGIONS:
        note = REGION_NOTES.get(slug, "")
        links = ", ".join(f'<a href="/locations/sydney/{s}/">{n}</a>' for s, n in subs)
        note_html = f'<p class="note">{html.escape(note)}</p>' if note else ""
        out.append(f'<div class="area"><h3><a href="/locations/sydney/{slug}/">{name}</a></h3>{note_html}<p>{links}</p></div>')
    return '<div class="areas area-guide">' + "\n".join(out) + "</div>"

def service_options():
    opts = ['<option value="">Choose a service</option>', '<option>Living Room Renovation (full room)</option>']
    opts += [f"<option>{html.escape(s[1])}</option>" for s in SERVICES]
    opts.append("<option>Several services / not sure yet</option>")
    return "\n".join(opts)

def budget_options():
    return '<option value="">Choose a budget</option>\n' + "\n".join(f"<option>{b}</option>" for b in BUDGETS) + "\n<option>Not sure yet</option>"

def quote_form(url="/contact-us/", heading_id="quote-form"):
    return f'''<form class="quote-form" id="{heading_id}" data-email="{EMAIL}" action="{FORM_ACTION}" method="POST">
<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
<input type="hidden" name="subject" value="New living room renovation enquiry">
<input type="hidden" name="from_name" value="Website quote form">
<input type="hidden" name="redirect" value="{SITE}{url}?sent=1#quote-form">
<input type="hidden" name="page" value="{SITE}{url}">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="form-grid">
<label>Full name<input name="name" autocomplete="name" required></label>
<label>Email<input type="email" name="email" autocomplete="email" required></label>
<label><span>Phone <span class="opt">(optional)</span></span><input type="tel" name="phone" autocomplete="tel"></label>
<label>Suburb<input name="suburb" autocomplete="address-level2" placeholder="e.g. Liverpool" required></label>
<label>Service you need<select name="service" required>
{service_options()}
</select></label>
<label>Your budget<select name="budget" required>
{budget_options()}
</select></label>
<label><span>Property type <span class="opt">(optional)</span></span><select name="property_type"><option value="">Choose one</option><option>House</option><option>Apartment or unit (strata)</option><option>Townhouse</option><option>Terrace or heritage home</option><option>Other</option></select></label>
<label><span>Preferred start <span class="opt">(optional)</span></span><select name="timeframe"><option value="">Choose one</option><option>As soon as possible</option><option>In 1 to 3 months</option><option>In 3 to 6 months</option><option>Just planning for now</option></select></label>
<label class="full">Tell us about your living room<textarea name="message" placeholder="Room size, what you'd like changed, anything that worries you (walls, strata, old ceilings)..." required></textarea></label>
<label class="full"><span>Photos of the room<span class="opt">(optional, up to 5 MB)</span></span><input type="file" name="attachment" accept="image/*"></label>
</div>
<button class="btn" type="submit">Get My Renovation Quote</button>
<div class="form-status" role="status" aria-live="polite" hidden></div>
<p class="form-note">We reply by email, usually within one business day. Your details are only used to answer your enquiry. Read our <a href="/privacy-policy/">privacy policy</a>.</p>
</form>'''

def quote_band(url):
    return f'''<section class="section quote-band" id="quote" aria-labelledby="quote-band-h">
<div class="wrap">
<div class="split" style="align-items:start">
<div>
<p class="eyebrow">Free, itemised quote</p>
<h2 id="quote-band-h">Discuss Your Living Room Renovation Project</h2>
<p class="answer">Tell us about your room, pick a service and a budget, and add a photo if you can. We reply by email, usually within one business day, and the site visit and quote are free.</p>
<h3>What happens after you send the form</h3>
<ol class="steps">
<li><strong>We reply by email</strong> with first thoughts and any questions about the room.</li>
<li><strong>Site visit and measure.</strong> We check floors, walls, wiring, ceilings and any strata or heritage rules.</li>
<li><strong>Itemised quote.</strong> Every trade, quantity, inclusion and exclusion in writing.</li>
<li><strong>Plan and start.</strong> Selections, approvals and a start date that suits you.</li>
</ol>
<ul class="ticks">
<li>NSW licensed and ABN registered, with written contracts for every job</li>
<li>Living rooms only, from $6,000 refreshes to $100,000+ luxury builds</li>
<li>Head office in Edmondson Park, working across Greater Sydney</li>
</ul>
<p class="muted">Prefer email? Write to <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
<div>
<div id="sent-notice" class="notice" hidden>Thanks, your enquiry has been sent. We'll be in touch by email soon.</div>
{quote_form(url)}
</div>
</div>
</div>
</section>'''

def header(url, prefix):
    items = "".join(f'<li><a href="{u}"{" aria-current=\"page\"" if u == url else ""}>{n}</a></li>' for n, u in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap header-inner">
<a class="logo" href="/" aria-label="{BRAND} home"><span class="logo-badge"><img src="{img(prefix, "brand/logo-header-150.webp")}" alt="{BRAND} logo" width="150" height="110"></span><span class="logo-text">Living Room<small>Renovations Sydney</small></span></a>
<nav class="nav" aria-label="Main"><ul>{items}</ul></nav>
<a class="btn btn-sm header-cta" href="{CTA_URL}">Discuss My Project</a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav">Menu</button>
</div>
<nav class="mobile-nav" id="mobile-nav" aria-label="Mobile"><div class="wrap"><ul>{items}</ul><a class="btn" href="{CTA_URL}">Discuss My Project</a></div></nav>
</header>'''

def footer(prefix):
    popular = ["open-plan-living-renovation", "living-room-tv-media-wall-installation", "living-room-custom-cabinetry", "living-room-flooring-installation", "living-room-ceiling-renovation", "living-room-lighting-installation", "living-room-fireplace-renovation", "apartment-living-room-renovations"]
    names = {s[0]: s[1] for s in SERVICES}
    svc = "".join(f'<li><a href="/services/{s}/">{names[s]}</a></li>' for s in popular) + '<li><a href="/services/">All services</a></li>'
    reg = "".join(f'<li><a href="/locations/sydney/{s}/">{n}</a></li>' for s, n, _ in REGIONS[:7]) + '<li><a href="/locations/">All locations</a></li>'
    return f'''<footer class="site-footer">
<div class="wrap footer-grid">
<div class="footer-brand">
<a class="logo-badge" href="/"><img src="{img(prefix, "brand/logo-header-150.webp")}" alt="{BRAND} logo" width="150" height="110" loading="lazy"></a>
<p>Living rooms, lounge rooms and open-plan living areas renovated across Sydney by one NSW licensed team, from the first measure to handover.</p>
<p><strong>Head office</strong><br>Edmondson Park, Sydney NSW 2174</p>
<p><strong>Email</strong><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<a class="btn btn-sm footer-cta" href="{CTA_URL}">Discuss My Renovation Project</a>
</div>
<div><p class="footer-h">Services</p><ul>{svc}</ul></div>
<div><p class="footer-h">Locations</p><ul>{reg}</ul></div>
<div><p class="footer-h">Company</p><ul><li><a href="/about-us/">About us</a></li><li><a href="/projects/">Projects</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contact-us/">Contact us</a></li><li><a href="/privacy-policy/">Privacy policy</a></li><li><a href="/terms/">Website terms</a></li></ul></div>
</div>
<div class="wrap copy"><span>&copy; {BRAND}. All rights reserved.</span><span>Serving Greater Sydney, NSW, Australia</span></div>
</footer>
<a class="mobile-cta" href="{CTA_URL}">Discuss My Project</a>
<script src="{prefix}assets/js/main.js?v={JS_V}" defer></script>'''

def business_schema():
    return {
        "@type": ["HomeAndConstructionBusiness", "GeneralContractor"],
        "@id": SITE + "/#business", "name": BRAND, "url": SITE + "/", "email": EMAIL,
        "logo": SITE + "/assets/images/brand/logo-640.webp",
        "image": SITE + "/assets/images/home/living-room-renovation-luxury-01.webp",
        "address": {"@type": "PostalAddress", "addressLocality": OFFICE["locality"], "addressRegion": OFFICE["region"], "postalCode": OFFICE["postcode"], "addressCountry": "AU"},
        "areaServed": [{"@type": "City", "name": "Sydney"}] + [{"@type": "Place", "name": r[1] + ", Sydney NSW"} for r in REGIONS],
        "priceRange": "$6,000 - $100,000+",
        "description": "NSW licensed, ABN-registered living room renovation business based in Edmondson Park, renovating living rooms, lounge rooms and open-plan living areas across Greater Sydney.",
        "knowsAbout": ["Living room renovation", "Open-plan living", "Custom cabinetry", "Media walls", "Flooring installation", "Ceiling renovation", "Lighting installation", "Fireplace renovation"],
    }

def schema(url, title, desc, stype, crumb, extra):
    graph = [business_schema(),
             {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BRAND, "inLanguage": "en-AU", "publisher": {"@id": SITE + "/#business"}},
             {"@type": stype, "@id": SITE + url + "#webpage", "url": SITE + url, "name": title, "description": desc, "inLanguage": "en-AU", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#business"}}]
    if url != "/":
        trail = [("Home", SITE + "/")]
        if url.startswith("/services/") and url != "/services/":
            trail.append(("Services", SITE + "/services/"))
        if url.startswith("/blog/") and url != "/blog/":
            trail.append(("Blog", SITE + "/blog/"))
        trail.append((crumb, SITE + url))
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trail)]})
    graph += extra
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)

def faq_schema(body):
    qs = re.findall(r"<summary>(.*?)</summary>\s*<div>(.*?)</div>", body, re.S)
    if not qs: return []
    strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()
    return [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qs]}]

def responsive_images(page, prefix):
    """Give every large photo a 768px srcset option so phones and tablets download a smaller file."""
    def fix(m):
        tag = m.group(0)
        if "srcset=" in tag: return tag
        src = re.search(r'src="([^"]+\.webp)"', tag)
        if not src: return tag
        path = src.group(1)
        small = path[:-5] + "-768.webp"
        if not os.path.exists(os.path.join(ROOT, small[len(prefix):])): return tag
        if "svc-card" in m.string[max(0, m.start() - 80):m.start()]:
            sizes = "(min-width: 1040px) 400px, (min-width: 700px) 50vw, 100vw"
        elif 'fetchpriority="high"' in tag and "hero-media" in m.string[max(0, m.start() - 60):m.start()]:
            sizes = "100vw"
        else:
            sizes = "(min-width: 900px) 600px, 100vw"
        return tag.replace(' src="', f' srcset="{small} 768w, {path} 1536w" sizes="{sizes}" src="', 1)
    return re.sub(r"<img\b[^>]*>", fix, page)

def label_table_cells(page):
    """Copy each column heading onto its cells as data-l, so tables can stack on phones."""
    def table(m):
        t = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", t.split("</thead>")[0], re.S)] if "</thead>" in t else []
        if not heads: return t
        head, body = t.split("</thead>", 1)
        def row(r):
            i = [0]
            def cell(c):
                lab = heads[i[0]] if i[0] < len(heads) else ""
                i[0] += 1
                return f'<td data-l="{html.escape(lab)}"'
            return re.sub(r"<td(?=[\s>])", cell, r.group(0))
        return head + "</thead>" + re.sub(r"<tr>.*?</tr>", row, body, flags=re.S)
    return re.sub(r"<table>.*?</table>", table, page, flags=re.S)

def build():
    for url, src, title, desc, stype, crumb in PAGES + [ERROR_PAGE]:
        is_error = url == ERROR_PAGE[0]
        depth = url.strip("/").count("/") + (1 if url != "/" else 0)
        prefix = "/" if is_error else "../" * depth
        body = open(os.path.join(ROOT, "src", "pages", src), encoding="utf-8").read()
        body = (body.replace("{{A}}", prefix).replace("{{CTA}}", CTA_URL)
                    .replace("{{SERVICE_CARDS}}", service_cards(prefix, featured_only=True))
                    .replace("{{ALL_SERVICE_CARDS}}", service_cards(prefix))
                    .replace("{{SERVICES_BY_CATEGORY}}", services_by_category(prefix))
                    .replace("{{AREAS}}", areas_block())
                    .replace("{{AREA_GUIDE}}", area_guide())
                    .replace("{{REGION_COUNT}}", str(len(REGIONS)))
                    .replace("{{SUBURB_COUNT}}", str(sum(len(r[2]) for r in REGIONS)))
                    .replace("{{QUOTE_FORM}}", quote_form(url))
                    .replace("{{EMAIL}}", EMAIL))
        body = re.sub(r"\{\{RELATED:([^}]+)\}\}", lambda m: related_cards(prefix, m.group(1)), body)
        extra = faq_schema(body)
        if url.startswith("/services/") and url != "/services/":
            extra.append({"@type": "Service", "@id": SITE + url + "#service", "name": crumb, "serviceType": crumb, "url": SITE + url,
                          "provider": {"@id": SITE + "/#business"}, "areaServed": {"@type": "City", "name": "Sydney"},
                          "description": desc})
        if url == "/":
            extra.append({"@type": "Service", "name": "Living room renovation", "serviceType": "Living room renovation", "provider": {"@id": SITE + "/#business"}, "areaServed": {"@type": "City", "name": "Sydney"},
                          "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Living room services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1], "url": SITE + "/services/" + s[0] + "/"}} for s in SERVICES]}})
        hero_preload = (f'\n<link rel="preload" as="image" href="{prefix}assets/images/home/living-room-renovation-luxury-01.webp" imagesrcset="{prefix}assets/images/home/living-room-renovation-luxury-01-768.webp 768w, {prefix}assets/images/home/living-room-renovation-luxury-01.webp 1536w" imagesizes="100vw" fetchpriority="high">' if url == "/" else "")
        og_img = SITE + "/assets/images/home/living-room-renovation-luxury-01.webp"
        hero = re.search(r'<img[^>]*?src="[^"]*?assets/images/([^"]+?\.webp)"', body)
        if hero and url != "/": og_img = SITE + "/assets/images/" + hero.group(1)
        if url in BLOG_META:
            _h1 = re.search(r"<h1>(.*?)</h1>", body, re.S)
            extra.append({"@type": "BlogPosting", "@id": SITE + url + "#article", "headline": html.unescape(re.sub(r"<[^>]+>", "", _h1.group(1))) if _h1 else title,
                          "description": desc, "image": og_img, "datePublished": BLOG_META[url][4], "dateModified": LASTMOD.get(url, DEFAULT_LASTMOD),
                          "author": {"@id": SITE + "/#business"}, "publisher": {"@id": SITE + "/#business"}, "mainEntityOfPage": {"@id": SITE + url + "#webpage"},
                          "inLanguage": "en-AU", "wordCount": len(re.sub(r"<[^>]+>", " ", body).split())})
        if is_error:
            canonical, ld_json = '<meta name="robots" content="noindex, follow">', ""
        else:
            canonical = '<link rel="canonical" href="' + SITE + url + '">'
            ld_json = '<script type="application/ld+json">\n' + schema(url, title, desc, stype, crumb, extra) + '\n</script>' 
        page = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{canonical}
<meta name="theme-color" content="#121212">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}assets/images/brand/logo-header-150.webp" type="image/webp">
<link rel="stylesheet" href="{prefix}assets/css/styles.min.css?v={CSS_V}">{hero_preload}
{ld_json}
</head>
<body>
{header(url, prefix)}
<main id="main">
{body}
{quote_band(url) if url not in ("/contact-us/", ERROR_PAGE[0]) else ""}
</main>
{footer(prefix)}
</body>
</html>
'''
        out = os.path.join(ROOT, url.strip("/")) if is_error else (os.path.join(ROOT, url.strip("/"), "index.html") if url != "/" else os.path.join(ROOT, "index.html"))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        page = label_table_cells(responsive_images(page, prefix))
        if is_error: page = page.replace('href="#quote-form"', 'href="/contact-us/#quote-form"')
        open(out, "w", encoding="utf-8").write(page)
        words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", body, flags=re.S)).split())
        print(f"{url:22s} {words:6d} words -> {os.path.relpath(out, ROOT)}")

def sitemap():
    urls = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u, DEFAULT_LASTMOD)}</lastmod></url>\n" for u, *_ in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

if __name__ == "__main__":
    build()
    sitemap()
