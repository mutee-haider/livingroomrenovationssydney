# Site structure and internal link plan: Living Room Renovations Sydney

Built with the seo-content-writing-skill (Section 20 new-site build, Section 11 architecture, 10.2 cannibalization) from the client's brief and the research sheet Mutee pasted (59 columns: SERP and competitor analysis, content gap analysis, Koray blueprint, 4,100+ keyword rows with tier/cluster/intent/priority, Sydney SA4/LGA location table).

**Status (29 Dec 2026):** built and live in the repo: homepage, services hub, projects, about, contact, blog hub, privacy policy, locations hub, website terms, the 404 page (`404.html`, noindex, absolute paths) and all twenty-five service pages: open-plan living renovation, living room extension, garage-to-living room conversion, living room ceiling renovation, popcorn ceiling removal, plastering, painting, feature wall installation, TV and media wall installation, custom cabinetry, flooring installation, floor sanding and polishing, lighting installation, fireplace renovation, door replacement, window replacement, skylight installation, curtains blinds and shutters, air conditioning installation, underfloor heating, dining room renovations, living room interior design, water damage restoration, apartment living room renovations and heritage living room restorations (source in `src/pages/services/`, listed in `SERVICE_PAGES` in `tools/build.py`), plus the first blog post, the living room renovation timeline guide (source in `src/pages/blog/`, listed in `BLOG_POSTS`, with BlogPosting schema). Every other page is still a folder with a blank `index.html`. The 28 Dec batch (flooring, sanding, lighting, fireplace, doors) was written after fresh SERP, competitor and forum research, with 2026 prices and NSW rules cited to official sources, ahead of Google's preannounced January 2027 core update (freshness and longer, complex questions). Floor sanding has no supplied image set yet; its card and hero use a copy of `living-room-floor-tiling-luxury-01` saved as `assets/images/services/living-room-floor-sanding-polishing/`. The 29 Dec batch (windows, skylights, curtains blinds and shutters, air conditioning, underfloor heating) followed the same research standard. Underfloor heating and curtains have no supplied image sets; their cards and heroes use copies of `living-room-flooring-installation-luxury-01` and `living-room-water-damage-restoration-luxury-01` saved in their own folders. Skylight and air conditioning cards still have no image. Second 29 Dec batch (dining room renovations, interior design, water damage restoration, apartment, heritage) published with the same research standard. Dining, interior design, apartment and heritage had no supplied images: dining uses a copy and a crop of `living-room-wall-removal-luxury-02`; interior design, apartment and heritage use copies of `living-room-plastering-luxury-01`, `living-room-lighting-installation-luxury-01` and `living-room-ceiling-renovation-luxury-01` in their own folders. Replace with real project photos when available.

**Link when published** (planned links held back from the five service pages until these pages have content): open-plan -> flooring installation, lighting installation, blog: is my wall load bearing, blog: council approval NSW; extension -> blog: council approval NSW; garage conversion -> blog: council approval NSW; ceiling renovation -> lighting installation, blog: asbestos in home renovations NSW; popcorn ceiling removal -> blog: asbestos in home renovations NSW (ceiling and popcorn now link to plastering and painting). Plastering -> water damage restoration, blog: asbestos in home renovations NSW; painting -> interior design; feature wall -> lighting installation, blog: living room renovation ideas; TV and media wall -> fireplace renovation, apartment living room renovations; custom cabinetry -> interior design, fireplace renovation, lighting installation, blog: living room renovation ideas, blog: luxury living room materials. Also link open-plan <-> dining room renovations once that page is written. Timeline guide (/blog/living-room-renovation-timeline/) -> blog: cosmetic vs full renovation, NSW renovation contract checklist, council approval for renovations NSW, asbestos in home renovations NSW, is my wall load bearing, strata renovation approval NSW; each of those posts links back to the timeline guide. 28 Dec batch: flooring installation -> apartment living room renovations, water damage restoration, blog: best flooring for living rooms, blog: strata renovation approval NSW; floor sanding -> heritage living room restorations, blog: best flooring for living rooms; lighting installation -> blog: living room lighting design guide, apartment living room renovations; fireplace renovation -> heritage living room restorations; door replacement -> heritage living room restorations. Links added in on 28 Dec: open-plan -> flooring installation and lighting installation; garage conversion -> flooring installation; ceiling renovation -> lighting installation; feature wall -> lighting installation; TV and media wall -> fireplace renovation; custom cabinetry -> fireplace renovation and lighting installation (those items are now off the list above). 29 Dec batch: window replacement -> heritage living room restorations, apartment living room renovations, blog: council approval NSW; skylight installation -> heritage living room restorations, blog: asbestos in home renovations NSW, blog: living room lighting design guide; curtains blinds and shutters -> interior design, apartment living room renovations, blog: living room renovation ideas; air conditioning installation -> apartment living room renovations, blog: strata renovation approval NSW; underfloor heating -> apartment living room renovations, blog: best flooring for living rooms. Links added in on 29 Dec: garage conversion -> window replacement; extension -> skylight installation; lighting installation -> skylight installation; flooring installation -> underfloor heating; fireplace renovation -> underfloor heating and air conditioning installation; ceiling renovation -> air conditioning installation; door replacement -> window replacement and curtains blinds and shutters (those items are now off the list above). Links added in on 29 Dec (second batch): open-plan -> dining room renovations; custom cabinetry -> interior design; painting -> interior design; plastering -> water damage restoration; flooring installation -> water damage restoration; TV and media wall -> apartment living room renovations; lighting installation -> apartment living room renovations; air conditioning installation -> apartment living room renovations; floor sanding -> heritage living room restorations; fireplace renovation -> heritage living room restorations; door replacement -> heritage living room restorations (those items are now off the list above). Still to link when convenient: window replacement, skylight, curtains and underfloor heating -> apartment or heritage pages; curtains -> interior design. New pages' blog links (strata approval, council approval, asbestos, renovation ideas) wait for those posts.

## 1. Folder tree

```
livingroomrenovationssydney/
├── about-us/
│   └── index.html
├── assets/
│   ├── css/
│   │   └── styles.css
│   ├── images/
│   │   ├── before-after/
│   │   ├── brand/
│   │   ├── home/
│   │   └── services/
│   └── js/
│       └── main.js
├── blog/
│   ├── apartment-vs-house-living-room-renovation/
│   │   └── index.html
│   ├── asbestos-in-home-renovations-nsw/
│   │   └── index.html
│   ├── best-flooring-for-living-rooms/
│   │   └── index.html
│   ├── cosmetic-vs-full-living-room-renovation/
│   │   └── index.html
│   ├── council-approval-for-renovations-nsw/
│   │   └── index.html
│   ├── how-to-compare-renovation-quotes-sydney/
│   │   └── index.html
│   ├── is-my-wall-load-bearing/
│   │   └── index.html
│   ├── living-room-lighting-design-guide/
│   │   └── index.html
│   ├── living-room-renovation-ideas/
│   │   └── index.html
│   ├── living-room-renovation-timeline/
│   │   └── index.html
│   ├── luxury-living-room-materials/
│   │   └── index.html
│   ├── nsw-renovation-contract-checklist/
│   │   └── index.html
│   ├── strata-renovation-approval-nsw/
│   │   └── index.html
│   └── index.html
├── contact-us/
│   └── index.html
├── docs/
│   ├── research/
│   │   └── seo-research-sheet.tsv
│   ├── skills/   (SEO skill files)
│   └── SITE-STRUCTURE.md
├── locations/
│   ├── sydney/
│   │   ├── austral/
│   │   │   └── index.html
│   │   ├── bankstown/
│   │   │   └── index.html
│   │   ├── blacktown/
│   │   │   └── index.html
│   │   ├── camden/
│   │   │   └── index.html
│   │   ├── campbelltown/
│   │   │   └── index.html
│   │   ├── canterbury-bankstown/
│   │   │   └── index.html
│   │   ├── castle-hill/
│   │   │   └── index.html
│   │   ├── casula/
│   │   │   └── index.html
│   │   ├── chatswood/
│   │   │   └── index.html
│   │   ├── eastern-suburbs/
│   │   │   └── index.html
│   │   ├── edmondson-park/
│   │   │   └── index.html
│   │   ├── fairfield/
│   │   │   └── index.html
│   │   ├── hills-district/
│   │   │   └── index.html
│   │   ├── hornsby/
│   │   │   └── index.html
│   │   ├── hurstville/
│   │   │   └── index.html
│   │   ├── ingleburn/
│   │   │   └── index.html
│   │   ├── inner-west/
│   │   │   └── index.html
│   │   ├── leppington/
│   │   │   └── index.html
│   │   ├── liverpool/
│   │   │   └── index.html
│   │   ├── manly/
│   │   │   └── index.html
│   │   ├── marrickville/
│   │   │   └── index.html
│   │   ├── merrylands/
│   │   │   └── index.html
│   │   ├── moorebank/
│   │   │   └── index.html
│   │   ├── narellan/
│   │   │   └── index.html
│   │   ├── north-shore/
│   │   │   └── index.html
│   │   ├── northern-beaches/
│   │   │   └── index.html
│   │   ├── oran-park/
│   │   │   └── index.html
│   │   ├── parramatta/
│   │   │   └── index.html
│   │   ├── penrith/
│   │   │   └── index.html
│   │   ├── prestons/
│   │   │   └── index.html
│   │   ├── randwick/
│   │   │   └── index.html
│   │   ├── rockdale/
│   │   │   └── index.html
│   │   ├── ryde/
│   │   │   └── index.html
│   │   ├── south-west-sydney/
│   │   │   └── index.html
│   │   ├── st-george-and-sutherland-shire/
│   │   │   └── index.html
│   │   ├── sutherland/
│   │   │   └── index.html
│   │   ├── sydney-cbd/
│   │   │   └── index.html
│   │   ├── sydney-cbd-and-city/
│   │   │   └── index.html
│   │   └── western-sydney/
│   │       └── index.html
│   └── index.html
├── privacy-policy/
│   └── index.html
├── projects/
│   └── index.html
├── services/
│   ├── apartment-living-room-renovations/
│   │   └── index.html
│   ├── dining-room-renovations/
│   │   └── index.html
│   ├── garage-to-living-room-conversion/
│   │   └── index.html
│   ├── heritage-living-room-restorations/
│   │   └── index.html
│   ├── living-room-air-conditioning-installation/
│   │   └── index.html
│   ├── living-room-ceiling-renovation/
│   │   └── index.html
│   ├── living-room-curtains-blinds-shutters/
│   │   └── index.html
│   ├── living-room-custom-cabinetry/
│   │   └── index.html
│   ├── living-room-door-replacement/
│   │   └── index.html
│   ├── living-room-extension/
│   │   └── index.html
│   ├── living-room-feature-wall-installation/
│   │   └── index.html
│   ├── living-room-fireplace-renovation/
│   │   └── index.html
│   ├── living-room-floor-sanding-polishing/
│   │   └── index.html
│   ├── living-room-flooring-installation/
│   │   └── index.html
│   ├── living-room-interior-design/
│   │   └── index.html
│   ├── living-room-lighting-installation/
│   │   └── index.html
│   ├── living-room-painting/
│   │   └── index.html
│   ├── living-room-plastering/
│   │   └── index.html
│   ├── living-room-popcorn-ceiling-removal/
│   │   └── index.html
│   ├── living-room-skylight-installation/
│   │   └── index.html
│   ├── living-room-tv-media-wall-installation/
│   │   └── index.html
│   ├── living-room-underfloor-heating/
│   │   └── index.html
│   ├── living-room-water-damage-restoration/
│   │   └── index.html
│   ├── living-room-window-replacement/
│   │   └── index.html
│   ├── open-plan-living-renovation/
│   │   └── index.html
│   └── index.html
├── terms/
│   └── index.html
├── 404.html
├── index.html
├── robots.txt
└── sitemap.xml
```

## 1b. URL pattern (from the structure in Mutee's research sheet)

| Pattern | Used for | Status |
|---|---|---|
| `/` | Homepage (owns "living room renovations Sydney") | Blank |
| `/services/` and `/services/{service}/` | Services hub + 25 services | Blank |
| `/locations/` | Locations hub (all regions and suburbs) | Blank |
| `/locations/sydney/{region}/` | 10 region pages | Blank |
| `/locations/sydney/{suburb}/` | 29 suburb pages (flat URL; parent region set in breadcrumb and links) | Blank |
| `/locations/sydney/{suburb}/{service}/` | Suburb + service pages | **Not built yet.** Add only for a combination with real demand and a real local project (the research itself warns against automated suburb x service grids) |
| `/blog/` and `/blog/{post}/` | Blog hub + 13 posts | Blank |
| `/projects/` | Projects gallery + case studies | Blank (lowercase; the sheet's `/Projects/` would create a case-sensitive duplicate URL) |
| `/about-us/`, `/contact-us/` | Standard pages; contact holds the one quote form | Blank |

Adapted from the sheet's template, which was written for a national site:
- `/locations/sydney/` is **not** its own page: it would compete with the homepage for "living room renovations Sydney". Redirect it to `/locations/` (301) when the site goes live.
- The sheet's `/locations/living-room-renovations-sydney/` (state page) and `/locations/sydney/{service}/` (Sydney + service) are left out for the same reason: the homepage and the service pages already own those terms.
- The sheet's `/services/living-room-renovations-sydney/` money page is the homepage here.

## 2. Business facts (client-confirmed)

| Item | Value |
|---|---|
| Brand | Living Room Renovations Sydney |
| Email (form + CTA) | livingroomrenovationssydney@gmail.com |
| Base | South West Sydney |
| Phone, ABN, licence no. | [BUSINESS TO CONFIRM] |
| Price: refresh | about $6,000 to $15,000+ (some quotes near $20,000 for paint, flooring and lighting) |
| Price: structural / premium | $30,000 to $100,000+ when opening walls, adding custom joinery or a feature fireplace |
| Services | 25 service pages: Mutee's exact list (items 2-23) + apartment/strata and heritage (added back by Mutee) + dining room renovations (added by Mutee). Item 1 "Living Room Renovation" is the homepage (Mutee chose this). Luxury and small living rooms are homepage sections |
| Areas | 10 regions, 21 starting suburbs, then 8 more South West suburbs near the base |

### Quote form spec (one form, on `/contact-us/#quote-form`)
- Every CTA on the site links to this one form. Sends to livingroomrenovationssydney@gmail.com.
- Fields: name, phone, email, suburb, **service** (dropdown with all 26 services (Living Room Renovation + the 25 service pages) + "Not sure yet / several"), **budget** (select: $6,000+ / $15,000+ / $20,000+ / $35,000+ / $50,000+ / $100,000+), project details, optional photos.
- **Header CTA (every page): "Discuss My Project"**, a button linking to `/contact-us/#quote-form`.
- **Every other CTA also links to `/contact-us/#quote-form`.** No CTA goes anywhere else (no mailto, no separate quote page). Wording by placement:
  - Hero button: "Get My Renovation Quote"
  - Mid-page after pricing or process: "Discuss My Renovation Project"
  - Final CTA block on every page: "Discuss My Project" + secondary "Get My Renovation Quote"
  - Homepage cost section: "Price My Project"
  - Area pages: "Discuss My Renovation Project in [Area]"
  - Guides: one soft in-text CTA: "Discuss My Project"
  - Projects: "Plan My Living Room Renovation"
- On `/contact-us/` itself the header button scrolls to the form; the form's submit button reads "Get My Renovation Quote".
- In-content CTA links count as conversion links, not SEO anchors, so they may repeat across pages.

### Keyword data supplied
| Keyword | Volume | KD | Source |
|---|---|---|---|
| living room renovations sydney | ~1.3K | 63 | Mutee's tool (SERP paste) |
| living room renovation | 170 | 14 | research sheet |
| living room renovations | 70 | 17 | research sheet |
| living room design renovations | 70 | 35 | research sheet |
| cost to renovate living room | 20 | - | research sheet |
| how to renovate a living room | 20 | - | research sheet |

Everything else in the sheet is a "research candidate" with no volume (P0 / P1 / P2 priority). P0 clusters used for page ownership: core service, contractor hire, quotes, luxury, open plan, room type/scope (small, living + dining), property type (apartment, terrace, federation), pricing, NSW rules, structural.

### What the SERP shows (from Mutee's paste)
Local pack is apartment-renovation remodelers (Mr and Mrs Elias, Fine Touch Group, Eastern Suburbs Builder, Beau Reno). The AI Overview stresses custom joinery, flooring, lighting, paint and wall removal, a NSW-licensed builder, strata/council rules, cost per m2 with 10-20% contingency, fixed itemised quotes, holiday lead times and licence/HBC checks. Organic direct competitors: Tayron Projects, Sky House, Top Kitchen, Renofix, Shore Renovations. Pages here are planned to cover those points plus the gaps the sheet found (Sydney price tiers with inclusions, strata/approval facts, real local projects).

## 3. Keyword ownership rules (no cannibalization)

- **Homepage** owns "living room renovations Sydney" and its variants (renovation, lounge room, living area, remodelling, renovators, builders + Sydney). Nothing else targets these in title, H1 or anchors.
- **Services hub** is a navigational list, not a keyword page. **Locations hub** owns only the service-area cluster: "living room renovation service areas", "areas we serve / areas we service", "suburbs we service".
- **"Near me" terms belong to the homepage** (Mutee's call): living room renovations near me, living room renovation near me, lounge room renovations near me, living room renovation company / contractors near me. No other page targets them in title, H1 or anchors.
- **Luxury and small living rooms are homepage sections** (Mutee's call): `#luxury` owns luxury / high-end / premium / bespoke terms and `#small-spaces` owns small / compact / budget terms. No other page targets them.
- **Cost is covered on the homepage** (Mutee's call): a full `#cost` section with the client's price ranges owns every cost, price and budget query. There is no separate cost page, so no other page targets cost terms; pages that mention price link to `/#cost`. Blog posts on timelines, cosmetic vs full and comparing quotes support it.
- **Split pairs, each page stays on its side:** TV & media wall (the wall built around the TV) vs custom cabinetry (storage joinery) vs feature wall (decorative); flooring installation (new floors, incl. tiles) vs floor sanding & polishing (refinishing existing timber); ceiling renovation (replacement) vs popcorn ceiling removal (texture only, asbestos test first) vs plastering (repairs, relining); window replacement vs skylight vs curtains, blinds & shutters; living room extension (build outward) vs garage conversion (reuse the garage); air conditioning vs underfloor heating; interior design (design-only intent) vs homepage (design and build). Wall removal is part of open-plan living renovation. Apartment/strata service page = hire intent; the strata blog post = approval how-to; apartment-vs-house post = comparison. Heritage service page = hire intent; council and asbestos posts = how-to. Neither topic is targeted on the homepage.
- **Dining room vs open-plan:** `/services/dining-room-renovations/` owns the separate dining room ("dining room renovations Sydney"). Combined living + dining work, opening the wall between them and every "living and dining room" term stay on `/services/open-plan-living-renovation/`. The research sheet has no standalone dining room keywords yet, so research them before writing this page.
- **Decided:** Ryde stays under North Shore, as the client listed it (the page copy can say "Ryde and the Northern Districts"). The Sydney CBD and City region covers the wider inner city, so it doesn't compete with the Sydney CBD suburb page.
- **Regions vs suburbs:** each region owns "living room renovations [Region]"; each suburb owns its own name. The Sydney CBD suburb page owns "Sydney CBD"; the Sydney CBD and City region owns the wider inner city (Surry Hills, Pyrmont, Redfern, Glebe). Sutherland (suburb) vs St George and Sutherland Shire (region), and Bankstown vs Canterbury-Bankstown, follow the same rule.
- **Suburb pages** must carry real local detail (housing stock, council, strata mix, real jobs). A suburb page that would only swap the name is not published.
- **Blog posts** are informational and each links up to one commercial parent.
- **Case studies** go at `/projects/[suburb]-[project-type]/` when Mutee sends project images.

- **Images not yet matched to a page:** electrical-upgrades, floor-tiling, insulation, structural-repairs, wall-removal and wall-renovation image sets stay in `assets/images/services/` for related pages (lighting, flooring, open-plan, plastering). Nine services have no image set of their own (published pages borrow from related sets): popcorn ceiling, TV & media wall, floor sanding, air con, curtains/blinds/shutters, interior design, skylight, underfloor heating, garage conversion.

## 4. Page count

- Homepage (brand + main service + Sydney): 1
- About / trust: 1
- Contact / conversion: 1
- Legal: 2
- Service hub: 1
- Service: 25
- Location hub: 1
- Region page: 10
- Suburb page: 29
- Portfolio hub: 1
- Blog hub: 1
- Blog post (informational): 13
- **Total: 86 pages**

## 5. Page register (URL, parent, owned keyword cluster)

| # | URL | Page | Type | Parent | Owns (primary) | Secondary / tertiary | Keep off this page | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | `/` | Homepage | Homepage (brand + main service + Sydney) | `-` | living room renovations Sydney | living room renovation Sydney; lounge room renovations Sydney; Sydney living room renovations; living area renovations Sydney; living room remodelling Sydney; living room renovators Sydney; living room renovation builders Sydney; LUXURY (#luxury section): luxury / high end / premium / bespoke living room renovations Sydney; SMALL (#small-spaces section): small / compact / budget living room renovations Sydney, small lounge room renovations; COST CLUSTER (#cost section): living room renovation cost Sydney; how much does a living room renovation cost in Sydney; lounge room renovation cost Sydney; cost to renovate a living room | No single region, suburb or sub-service as a main topic. Also owns every cost/price query in a full #cost section: client ranges refresh $6k-$15k+ (some near $20k for paint, flooring, lighting), $50k-$100k+ for walls, custom joinery, feature fireplace. Tool data from Mutee: KD 63, ~1.3K/month. | - |
| 2 | `/about-us/` | About us | About / trust | `/` | about Living Room Renovations Sydney (brand) | who we are; licensed renovation builder Sydney [licence no. to confirm]; South West Sydney based | No service or suburb targeting. | - |
| 3 | `/contact-us/` | Contact and free quote (the one quote form) | Contact / conversion | `/` | living room renovation quote Sydney | free living room renovation quote; book a site inspection; contact Living Room Renovations Sydney | Every CTA on the site links here (#quote-form). | - |
| 4 | `/privacy-policy/` | Privacy policy | Legal | `/` | none (privacy utility page) | - | Footer only. | - |
| 5 | `/terms/` | Website terms | Legal | `/` | none (terms utility page) | - | Footer only. | - |
| 6 | `/services/` | Services hub | Service hub | `/` | our living room services (navigational) | list of every service with one line each | Not a keyword page: homepage owns 'living room renovation services Sydney'. | - |
| 7 | `/services/open-plan-living-renovation/` | Open-plan living renovation | Service | `/services/` | open plan living renovation Sydney | open plan living renovations Sydney; living and dining room renovations Sydney; kitchen and living room renovation; wall removal for open plan living; load bearing wall removal Sydney | Homepage owns 'living room renovations Sydney'. 'Is my wall load bearing' how-to = blog post. | Images: assets/images/services/open-plan-living-renovation/ |
| 8 | `/services/living-room-extension/` | Living room extension | Service | `/services/` | living room extension Sydney | family room extension; rear living extension; is it cheaper to renovate or extend a living room | Homepage owns 'living room renovations Sydney'. Converting an existing garage = garage conversion page. | Images: assets/images/services/living-room-extension/ |
| 9 | `/services/garage-to-living-room-conversion/` | Garage-to-living room conversion | Service | `/services/` | garage to living room conversion Sydney | garage conversion Sydney; convert garage into living space; garage conversion approval NSW | Homepage owns 'living room renovations Sydney'. New floor area built outward = extension page. | No images yet |
| 10 | `/services/living-room-ceiling-renovation/` | Ceiling renovation | Service | `/services/` | living room ceiling renovation Sydney | living room ceiling replacement cost Sydney; raked or coffered ceiling; bulkheads; cornice installation | Homepage owns 'living room renovations Sydney'. Popcorn texture removal = its own page; small patch repairs = plastering. | Images: assets/images/services/living-room-ceiling-renovation/ |
| 11 | `/services/living-room-popcorn-ceiling-removal/` | Popcorn ceiling removal | Service | `/services/` | popcorn ceiling removal Sydney | textured ceiling removal; stipple ceiling removal; asbestos testing popcorn ceiling | Homepage owns 'living room renovations Sydney'. Full ceiling replacement = ceiling renovation. Must state asbestos testing before removal. | No images yet |
| 12 | `/services/living-room-plastering/` | Plastering | Service | `/services/` | living room plastering Sydney | living room plastering cost Sydney; plaster and cornice repair; wall relining; patching cracks | Homepage owns 'living room renovations Sydney'. Full ceiling = ceiling renovation. | Images: assets/images/services/living-room-plastering/ |
| 13 | `/services/living-room-painting/` | Painting | Service | `/services/` | living room painting Sydney | living room painting price Sydney; interior painting; ceiling painting; colour selection | Homepage owns 'living room renovations Sydney'. Generic 'painters Sydney' is a different business type. | Images: assets/images/services/living-room-painting/ |
| 14 | `/services/living-room-feature-wall-installation/` | Feature wall installation | Service | `/services/` | feature wall installation Sydney | VJ panelling; timber slat wall; stone or tile feature wall; living room feature wall ideas | Homepage owns 'living room renovations Sydney'. A wall built around the TV = TV & media wall page. | Images: assets/images/services/living-room-feature-wall-installation/ |
| 15 | `/services/living-room-tv-media-wall-installation/` | TV and media wall installation | Service | `/services/` | TV media wall installation Sydney | media wall Sydney; TV wall unit; hidden cables and wall mounting; built-in TV wall with fireplace | Homepage owns 'living room renovations Sydney'. Freestanding storage joinery = custom cabinetry; decorative walls = feature wall. | Images: borrowed from feature-wall-installation, plastering and lighting-installation sets |
| 16 | `/services/living-room-custom-cabinetry/` | Custom cabinetry | Service | `/services/` | custom cabinetry Sydney | living room joinery Sydney; built-in shelving and storage; custom cabinets; window seats | Homepage owns 'living room renovations Sydney'. The TV wall itself = TV & media wall page. | Images: assets/images/services/living-room-custom-cabinetry/ |
| 17 | `/services/living-room-flooring-installation/` | Flooring installation | Service | `/services/` | flooring installation Sydney | timber flooring installation; hybrid and laminate flooring installers Sydney; floor tiling; acoustic underlay | Homepage owns 'living room renovations Sydney'. Refinishing existing floors = sanding & polishing; 'best flooring' comparison = blog post. | Images: assets/images/services/living-room-flooring-installation/ |
| 18 | `/services/living-room-floor-sanding-polishing/` | Floor sanding and polishing | Service | `/services/` | floor sanding and polishing Sydney | timber floor sanding Sydney; floor polishing; floorboard restoration; floor staining | Homepage owns 'living room renovations Sydney'. New floors = flooring installation. | Images: assets/images/services/living-room-floor-sanding-polishing/ (copy of floor-tiling luxury-01) plus before-after comparison-01; real sanding photos wanted |
| 19 | `/services/living-room-lighting-installation/` | Lighting installation | Service | `/services/` | living room lighting installation Sydney | cost of living room downlights Sydney; pendant and feature lighting; LED strip lighting; power points and dimmers | Homepage owns 'living room renovations Sydney'. Lighting design how-to = blog post. | Images: assets/images/services/living-room-lighting-installation/ |
| 20 | `/services/living-room-fireplace-renovation/` | Fireplace renovation | Service | `/services/` | fireplace renovation Sydney | fireplace makeover; gas fireplace installation Sydney; feature fireplace; fireplace removal | Homepage owns 'living room renovations Sydney'. - | Images: assets/images/services/living-room-fireplace-renovation/ |
| 21 | `/services/living-room-door-replacement/` | Door replacement | Service | `/services/` | door replacement Sydney | sliding door replacement; French doors; bi-fold doors; widen doorway between living and dining | Homepage owns 'living room renovations Sydney'. Windows = window replacement. | Images: assets/images/services/living-room-door-replacement/ |
| 22 | `/services/living-room-window-replacement/` | Window replacement | Service | `/services/` | window replacement Sydney | double glazed windows Sydney; aluminium and timber window replacement; bay windows | Homepage owns 'living room renovations Sydney'. Roof glazing = skylight page; window coverings = curtains, blinds & shutters. | Images: assets/images/services/living-room-window-replacement/ |
| 23 | `/services/living-room-skylight-installation/` | Skylight installation | Service | `/services/` | skylight installation Sydney | living room skylight; roof window installation; skylight cost Sydney; solar tube skylight | Homepage owns 'living room renovations Sydney'. Wall windows = window replacement. | No images yet |
| 24 | `/services/living-room-curtains-blinds-shutters/` | Curtains, blinds and shutters | Service | `/services/` | curtains blinds and shutters Sydney | plantation shutters Sydney; motorised blinds; sheer curtains living room; roller blinds | Homepage owns 'living room renovations Sydney'. The windows themselves = window replacement. | No images yet |
| 25 | `/services/living-room-air-conditioning-installation/` | Air conditioning installation | Service | `/services/` | living room air conditioning installation Sydney | split system installation living room; ducted air conditioning Sydney; reverse cycle air con | Homepage owns 'living room renovations Sydney'. Floor heating = underfloor heating page. | No images yet |
| 26 | `/services/living-room-underfloor-heating/` | Underfloor heating | Service | `/services/` | underfloor heating Sydney | electric underfloor heating; hydronic underfloor heating; underfloor heating under timber or tiles; running costs | Homepage owns 'living room renovations Sydney'. Air con = air conditioning page. | No images yet |
| 27 | `/services/living-room-interior-design/` | Interior design | Service | `/services/` | living room interior design Sydney | living room interior designer Sydney; living room design and renovation; space planning; colour and material selection | Homepage owns 'living room renovations Sydney'. Design + build of the whole room in Sydney = homepage; ideas content = blog post. | No images yet |
| 28 | `/services/living-room-water-damage-restoration/` | Water damage restoration | Service | `/services/` | water damage restoration Sydney | water damaged ceiling repair; flood damaged floor replacement; repairs after a leak; mould after a leak | Homepage owns 'living room renovations Sydney'. Frame as rebuild after water damage unless emergency drying is offered. | Images: assets/images/services/living-room-water-damage-restoration/ |
| 29 | `/services/apartment-living-room-renovations/` | Apartment and strata living room renovations | Service | `/services/` | apartment living room renovations Sydney | strata living room renovations Sydney; unit living room renovation; apartment renovation Sydney; cost to renovate a strata apartment living room | Homepage owns 'living room renovations Sydney'. Hire intent only. Strata approval how-to = strata blog post; apartment vs house comparison = blog post. | No images yet |
| 30 | `/services/heritage-living-room-restorations/` | Heritage and period living room restorations | Service | `/services/` | heritage living room renovations Sydney | federation home living room renovation; terrace house living room renovations Sydney; californian bungalow living room; period cornice and ceiling restoration | Homepage owns 'living room renovations Sydney'. Approval how-to = council blog post; asbestos = blog post. | No images yet |
| 30a | `/services/dining-room-renovations/` | Dining room renovations | Service | `/services/` | dining room renovations Sydney | dining room renovation Sydney; secondary and tertiary terms to research (the sheet has no standalone dining room keywords) | Homepage owns 'living room renovations Sydney'. Combined living + dining, wall removal and all 'living and dining room' terms = open-plan page. Cost terms stay with the homepage #cost section (link to `/#cost`). | No images yet |
| 31 | `/locations/` | Locations hub | Location hub | `/` | living room renovation service areas | areas we serve; areas we service; suburbs we service; Sydney regions we cover; map + 10 regions + suburb list | 'Sydney' terms and all 'near me' terms stay on the homepage (Mutee's call). Region names are links only; each region page owns its own name. | Built 25 Dec 2026 |
| 32 | `/locations/sydney/western-sydney/` | Living room renovations Western Sydney | Region page | `/locations/` | living room renovations Western Sydney | lounge room renovations Western Sydney; renovation builders Western Sydney; local examples: Parramatta, Blacktown, Penrith, Merrylands, Westmead, Mount Druitt, St Marys | Only this region; its suburb pages own their own names. | - |
| 33 | `/locations/sydney/south-west-sydney/` | Living room renovations South West Sydney | Region page | `/locations/` | living room renovations South West Sydney | lounge room renovations South West Sydney; renovation builders South West Sydney; local examples: Liverpool, Campbelltown, Camden, Fairfield, Casula, Narellan, Oran Park | Only this region; its suburb pages own their own names. | - |
| 34 | `/locations/sydney/hills-district/` | Living room renovations Hills District | Region page | `/locations/` | living room renovations Hills District | lounge room renovations Hills District; renovation builders Hills District; local examples: Castle Hill, Baulkham Hills, Kellyville, Rouse Hill, Bella Vista | Only this region; its suburb pages own their own names. | - |
| 35 | `/locations/sydney/sydney-cbd-and-city/` | Living room renovations Sydney CBD and City | Region page | `/locations/` | living room renovations City of Sydney (inner city) | lounge room renovations Sydney CBD and City; renovation builders Sydney CBD and City; local examples: City of Sydney area: Surry Hills, Pyrmont, Ultimo, Redfern, Glebe, Waterloo | Suburb page /locations/sydney/sydney-cbd/ owns 'Sydney CBD'; this page owns the wider inner city. | - |
| 36 | `/locations/sydney/inner-west/` | Living room renovations Inner West | Region page | `/locations/` | living room renovations Inner West | lounge room renovations Inner West; renovation builders Inner West; local examples: Marrickville, Newtown, Leichhardt, Balmain, Ashfield, Dulwich Hill, Annandale | Only this region; its suburb pages own their own names. | - |
| 37 | `/locations/sydney/eastern-suburbs/` | Living room renovations Eastern Suburbs | Region page | `/locations/` | living room renovations Eastern Suburbs | lounge room renovations Eastern Suburbs; renovation builders Eastern Suburbs; local examples: Randwick, Coogee, Maroubra, Bondi, Bronte, Double Bay, Paddington | Only this region; its suburb pages own their own names. | - |
| 38 | `/locations/sydney/north-shore/` | Living room renovations North Shore | Region page | `/locations/` | living room renovations North Shore | lounge room renovations North Shore; renovation builders North Shore; local examples: Chatswood, Hornsby, Ryde, Lane Cove, Pymble, North Sydney, Mosman | Only this region; its suburb pages own their own names. Ryde stays here as the client listed it (decided); copy can say Ryde and the Northern Districts. | - |
| 39 | `/locations/sydney/northern-beaches/` | Living room renovations Northern Beaches | Region page | `/locations/` | living room renovations Northern Beaches | lounge room renovations Northern Beaches; renovation builders Northern Beaches; local examples: Manly, Dee Why, Mona Vale, Narrabeen, Avalon Beach, Brookvale | Only this region; its suburb pages own their own names. | - |
| 40 | `/locations/sydney/canterbury-bankstown/` | Living room renovations Canterbury-Bankstown | Region page | `/locations/` | living room renovations Canterbury-Bankstown | lounge room renovations Canterbury-Bankstown; renovation builders Canterbury-Bankstown; local examples: Bankstown, Campsie, Lakemba, Punchbowl, Revesby, Padstow | Only this region; its suburb pages own their own names. | - |
| 41 | `/locations/sydney/st-george-and-sutherland-shire/` | Living room renovations St George and Sutherland Shire | Region page | `/locations/` | living room renovations St George and Sutherland Shire | lounge room renovations St George and Sutherland Shire; renovation builders St George and Sutherland Shire; local examples: Hurstville, Rockdale, Kogarah, Sutherland, Cronulla, Miranda, Caringbah | Only this region; its suburb pages own their own names. | - |
| 42 | `/locations/sydney/parramatta/` | Living room renovations Parramatta | Suburb page | `/locations/sydney/western-sydney/` | living room renovations Parramatta | lounge room renovations Parramatta; living room renovation Parramatta | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 43 | `/locations/sydney/blacktown/` | Living room renovations Blacktown | Suburb page | `/locations/sydney/western-sydney/` | living room renovations Blacktown | lounge room renovations Blacktown; living room renovation Blacktown | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 44 | `/locations/sydney/penrith/` | Living room renovations Penrith | Suburb page | `/locations/sydney/western-sydney/` | living room renovations Penrith | lounge room renovations Penrith; living room renovation Penrith | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 45 | `/locations/sydney/merrylands/` | Living room renovations Merrylands | Suburb page | `/locations/sydney/western-sydney/` | living room renovations Merrylands | lounge room renovations Merrylands; living room renovation Merrylands | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 46 | `/locations/sydney/liverpool/` | Living room renovations Liverpool | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Liverpool | lounge room renovations Liverpool; living room renovation Liverpool | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 47 | `/locations/sydney/edmondson-park/` | Living room renovations Edmondson Park | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Edmondson Park | lounge room renovations Edmondson Park; living room renovation Edmondson Park | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 48 | `/locations/sydney/campbelltown/` | Living room renovations Campbelltown | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Campbelltown | lounge room renovations Campbelltown; living room renovation Campbelltown | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 49 | `/locations/sydney/camden/` | Living room renovations Camden | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Camden | lounge room renovations Camden; living room renovation Camden | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 50 | `/locations/sydney/fairfield/` | Living room renovations Fairfield | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Fairfield | lounge room renovations Fairfield; living room renovation Fairfield | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 51 | `/locations/sydney/casula/` | Living room renovations Casula | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Casula | lounge room renovations Casula; living room renovation Casula | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 52 | `/locations/sydney/prestons/` | Living room renovations Prestons | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Prestons | lounge room renovations Prestons; living room renovation Prestons | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 53 | `/locations/sydney/moorebank/` | Living room renovations Moorebank | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Moorebank | lounge room renovations Moorebank; living room renovation Moorebank | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 54 | `/locations/sydney/oran-park/` | Living room renovations Oran Park | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Oran Park | lounge room renovations Oran Park; living room renovation Oran Park | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 55 | `/locations/sydney/leppington/` | Living room renovations Leppington | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Leppington | lounge room renovations Leppington; living room renovation Leppington | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 56 | `/locations/sydney/austral/` | Living room renovations Austral | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Austral | lounge room renovations Austral; living room renovation Austral | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 57 | `/locations/sydney/ingleburn/` | Living room renovations Ingleburn | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Ingleburn | lounge room renovations Ingleburn; living room renovation Ingleburn | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 58 | `/locations/sydney/narellan/` | Living room renovations Narellan | Suburb page | `/locations/sydney/south-west-sydney/` | living room renovations Narellan | lounge room renovations Narellan; living room renovation Narellan | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 59 | `/locations/sydney/castle-hill/` | Living room renovations Castle Hill | Suburb page | `/locations/sydney/hills-district/` | living room renovations Castle Hill | lounge room renovations Castle Hill; living room renovation Castle Hill | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 60 | `/locations/sydney/sydney-cbd/` | Living room renovations Sydney CBD | Suburb page | `/locations/sydney/sydney-cbd-and-city/` | living room renovations Sydney CBD | lounge room renovations Sydney CBD; living room renovation Sydney CBD | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 61 | `/locations/sydney/marrickville/` | Living room renovations Marrickville | Suburb page | `/locations/sydney/inner-west/` | living room renovations Marrickville | lounge room renovations Marrickville; living room renovation Marrickville | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 62 | `/locations/sydney/randwick/` | Living room renovations Randwick | Suburb page | `/locations/sydney/eastern-suburbs/` | living room renovations Randwick | lounge room renovations Randwick; living room renovation Randwick | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 63 | `/locations/sydney/chatswood/` | Living room renovations Chatswood | Suburb page | `/locations/sydney/north-shore/` | living room renovations Chatswood | lounge room renovations Chatswood; living room renovation Chatswood | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 64 | `/locations/sydney/hornsby/` | Living room renovations Hornsby | Suburb page | `/locations/sydney/north-shore/` | living room renovations Hornsby | lounge room renovations Hornsby; living room renovation Hornsby | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 65 | `/locations/sydney/ryde/` | Living room renovations Ryde | Suburb page | `/locations/sydney/north-shore/` | living room renovations Ryde | lounge room renovations Ryde; living room renovation Ryde | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 66 | `/locations/sydney/manly/` | Living room renovations Manly | Suburb page | `/locations/sydney/northern-beaches/` | living room renovations Manly | lounge room renovations Manly; living room renovation Manly | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 67 | `/locations/sydney/bankstown/` | Living room renovations Bankstown | Suburb page | `/locations/sydney/canterbury-bankstown/` | living room renovations Bankstown | lounge room renovations Bankstown; living room renovation Bankstown | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 68 | `/locations/sydney/hurstville/` | Living room renovations Hurstville | Suburb page | `/locations/sydney/st-george-and-sutherland-shire/` | living room renovations Hurstville | lounge room renovations Hurstville; living room renovation Hurstville | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 69 | `/locations/sydney/rockdale/` | Living room renovations Rockdale | Suburb page | `/locations/sydney/st-george-and-sutherland-shire/` | living room renovations Rockdale | lounge room renovations Rockdale; living room renovation Rockdale | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 70 | `/locations/sydney/sutherland/` | Living room renovations Sutherland | Suburb page | `/locations/sydney/st-george-and-sutherland-shire/` | living room renovations Sutherland | lounge room renovations Sutherland; living room renovation Sutherland | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 71 | `/projects/` | Projects and before-after gallery | Portfolio hub | `/` | living room renovation projects Sydney | living room renovation before and after Sydney; our work | Case studies at /projects/[suburb]-[project-type]/ once Mutee sends project images. Before-after images: assets/images/before-after/. | - |
| 72 | `/blog/` | Blog hub | Blog hub | `/` | living room renovation blog (navigational) | homeowner guides | Hub only. | - |
| 73 | `/blog/living-room-renovation-timeline/` | How long a living room renovation takes | Blog post (informational) | `/blog/` | living room renovation timeline (+ how long does a living room renovation take) | living room renovation process; living room renovation stages / steps; renovation order; living room renovation checklist; renovation delays; open plan renovation sequence; can I live at home during a renovation; lounge room renovation timeline; living room renovation timeline Australia | Informational only. Links up to commercial parent /; never targets its money keyword. The homepage keeps only its short H2 timeline summary and links here. Published 25 Dec 2026. | Commercial parent: / |
| 74 | `/blog/cosmetic-vs-full-living-room-renovation/` | Cosmetic refresh vs full renovation | Blog post (informational) | `/blog/` | cosmetic vs full living room renovation | living room makeover vs renovation; partial vs complete renovation; what to repair before a cosmetic upgrade | Informational only. Links up to commercial parent /; never targets its money keyword. | Commercial parent: / |
| 75 | `/blog/how-to-compare-renovation-quotes-sydney/` | How to compare renovation quotes | Blog post (informational) | `/blog/` | how to compare renovation quotes Sydney | why living room renovation quotes vary; quote inclusions and exclusions; GST in renovation quotes | Informational only. Links up to commercial parent /; never targets its money keyword. | Commercial parent: / |
| 76 | `/blog/nsw-renovation-contract-checklist/` | NSW renovation contract checklist | Blog post (informational) | `/blog/` | NSW renovation contract checklist | written building contract over $5,000; 10% deposit cap; home building compensation insurance over $20,000; check builder licence NSW | Informational only. Links up to commercial parent /about-us/; never targets its money keyword. | Commercial parent: /about-us/ |
| 77 | `/blog/is-my-wall-load-bearing/` | How to tell if a wall is load bearing | Blog post (informational) | `/blog/` | how to tell if a wall is load bearing | what is a load bearing internal wall; LVL vs steel beam; temporary propping | Informational only. Links up to commercial parent /services/open-plan-living-renovation/; never targets its money keyword. | Commercial parent: /services/open-plan-living-renovation/ |
| 78 | `/blog/council-approval-for-renovations-nsw/` | Council approval for renovations in NSW | Blog post (informational) | `/blog/` | do I need council approval to renovate NSW | exempt development internal alterations NSW; complying development (CDC) vs DA; heritage conservation area renovation | Informational only. Links up to commercial parent /services/open-plan-living-renovation/; never targets its money keyword. | Commercial parent: /services/open-plan-living-renovation/ |
| 79 | `/blog/strata-renovation-approval-nsw/` | Strata renovation approval in NSW | Blog post (informational) | `/blog/` | strata renovation approval NSW | cosmetic vs minor vs major strata renovations; strata hard flooring acoustic certificate; special resolution for structural work | Informational only. Links up to commercial parent /services/apartment-living-room-renovations/; never targets its money keyword. | Commercial parent: /services/apartment-living-room-renovations/ |
| 80 | `/blog/apartment-vs-house-living-room-renovation/` | Renovating an apartment vs a house | Blog post (informational) | `/blog/` | apartment vs house living room renovation | access, lift bookings and work hours; noise rules; wall changes in apartments vs houses | Informational only. Links up to commercial parent /services/apartment-living-room-renovations/; never targets its money keyword. | Commercial parent: /services/apartment-living-room-renovations/ |
| 81 | `/blog/best-flooring-for-living-rooms/` | Best flooring for living rooms | Blog post (informational) | `/blog/` | best flooring for living room | timber vs hybrid vs carpet vs tiles; flooring for apartments and acoustics; pet-friendly flooring | Informational only. Links up to commercial parent /services/living-room-flooring-installation/; never targets its money keyword. | Commercial parent: /services/living-room-flooring-installation/ |
| 82 | `/blog/living-room-lighting-design-guide/` | Living room lighting design | Blog post (informational) | `/blog/` | living room lighting design | layered lighting living room; how many downlights for a living room; lighting after wall removal | Informational only. Links up to commercial parent /services/living-room-lighting-installation/; never targets its money keyword. | Commercial parent: /services/living-room-lighting-installation/ |
| 83 | `/blog/luxury-living-room-materials/` | Luxury living room materials | Blog post (informational) | `/blog/` | luxury living room materials | natural stone, timber veneer and premium finishes; upkeep and trade-offs | Informational only. Links up to commercial parent /; never targets its money keyword. | Commercial parent: / |
| 84 | `/blog/living-room-renovation-ideas/` | Living room renovation ideas | Blog post (informational) | `/blog/` | living room renovation ideas | modern living room ideas Australia; small living room ideas; living room makeover ideas on a budget | Informational only. Links up to commercial parent /; never targets its money keyword. | Commercial parent: / |
| 85 | `/blog/asbestos-in-home-renovations-nsw/` | Asbestos in older Sydney homes | Blog post (informational) | `/blog/` | asbestos in home renovations NSW | asbestos in ceiling linings; old vinyl flooring; asbestos check before renovating a pre-1990 home | Informational only. Links up to commercial parent /services/living-room-ceiling-renovation/; never targets its money keyword. | Commercial parent: /services/living-room-ceiling-renovation/ |

## 6. Internal link map

Also on every page: logo link to `/`, breadcrumb up to the parent, header nav (Services, Locations, Projects, Cost, Blog, About) and the header CTA button **Discuss My Project** to `/contact-us/#quote-form`. Every page also has a final CTA block linking to the same form (see section 2 for wording). Footer: Services hub, Locations hub, Contact, Privacy, Terms (no keyword-stuffed footer lists). Anchors below are unique to each target; vary them in body copy.

| URL | Links out to (in-content) | Linked from | Anchors for this page |
|---|---|---|---|
| `/` | `/about-us/`, `/contact-us/`, `/services/`, `/locations/`, `/projects/`, `/blog/`, `/`, `/services/open-plan-living-renovation/`, `/services/dining-room-renovations/`, `/services/living-room-extension/`, `/services/garage-to-living-room-conversion/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-lighting-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-door-replacement/`, `/services/living-room-window-replacement/`, `/services/living-room-skylight-installation/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-underfloor-heating/`, `/services/living-room-interior-design/`, `/services/living-room-water-damage-restoration/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/locations/sydney/western-sydney/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/hills-district/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/inner-west/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/st-george-and-sutherland-shire/` | `/`, `/about-us/`, `/blog/`, `/blog/apartment-vs-house-living-room-renovation/`, `/blog/asbestos-in-home-renovations-nsw/`, `/blog/best-flooring-for-living-rooms/`, `/blog/cosmetic-vs-full-living-room-renovation/`, `/blog/council-approval-for-renovations-nsw/`, `/blog/how-to-compare-renovation-quotes-sydney/`, `/blog/is-my-wall-load-bearing/`, `/blog/living-room-lighting-design-guide/`, `/blog/living-room-renovation-ideas/`, `/blog/living-room-renovation-timeline/`, `/blog/luxury-living-room-materials/`, `/blog/nsw-renovation-contract-checklist/`, `/blog/strata-renovation-approval-nsw/`, `/contact-us/`, `/locations/`, `/locations/sydney/austral/`, `/locations/sydney/bankstown/`, `/locations/sydney/blacktown/`, `/locations/sydney/camden/`, `/locations/sydney/campbelltown/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/castle-hill/`, `/locations/sydney/casula/`, `/locations/sydney/chatswood/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/fairfield/`, `/locations/sydney/hills-district/`, `/locations/sydney/hornsby/`, `/locations/sydney/hurstville/`, `/locations/sydney/ingleburn/`, `/locations/sydney/inner-west/`, `/locations/sydney/leppington/`, `/locations/sydney/liverpool/`, `/locations/sydney/manly/`, `/locations/sydney/marrickville/`, `/locations/sydney/merrylands/`, `/locations/sydney/moorebank/`, `/locations/sydney/narellan/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/oran-park/`, `/locations/sydney/parramatta/`, `/locations/sydney/penrith/`, `/locations/sydney/prestons/`, `/locations/sydney/randwick/`, `/locations/sydney/rockdale/`, `/locations/sydney/ryde/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sutherland/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/sydney-cbd/`, `/locations/sydney/western-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/garage-to-living-room-conversion/`, `/services/heritage-living-room-restorations/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-flooring-installation/`, `/services/living-room-interior-design/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-skylight-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-underfloor-heating/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/`, `/terms/` | Living Room Renovations Sydney; home; luxury living room work (to /#luxury); small-space renovations (to /#small-spaces); renovation costs in Sydney (to /#cost); what a renovation costs (to /#cost) |
| `/about-us/` | `/`, `/services/`, `/projects/`, `/contact-us/`, `/blog/nsw-renovation-contract-checklist/` | `/`, `/blog/nsw-renovation-contract-checklist/` | about our team; who we are |
| `/contact-us/` | `/`, `/services/`, `/locations/`, `/privacy-policy/`, `/terms/` | `/`, `/about-us/`, `/blog/apartment-vs-house-living-room-renovation/`, `/blog/asbestos-in-home-renovations-nsw/`, `/blog/best-flooring-for-living-rooms/`, `/blog/cosmetic-vs-full-living-room-renovation/`, `/blog/council-approval-for-renovations-nsw/`, `/blog/how-to-compare-renovation-quotes-sydney/`, `/blog/is-my-wall-load-bearing/`, `/blog/living-room-lighting-design-guide/`, `/blog/living-room-renovation-ideas/`, `/blog/living-room-renovation-timeline/`, `/blog/luxury-living-room-materials/`, `/blog/nsw-renovation-contract-checklist/`, `/blog/strata-renovation-approval-nsw/`, `/locations/`, `/locations/sydney/austral/`, `/locations/sydney/bankstown/`, `/locations/sydney/blacktown/`, `/locations/sydney/camden/`, `/locations/sydney/campbelltown/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/castle-hill/`, `/locations/sydney/casula/`, `/locations/sydney/chatswood/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/fairfield/`, `/locations/sydney/hills-district/`, `/locations/sydney/hornsby/`, `/locations/sydney/hurstville/`, `/locations/sydney/ingleburn/`, `/locations/sydney/inner-west/`, `/locations/sydney/leppington/`, `/locations/sydney/liverpool/`, `/locations/sydney/manly/`, `/locations/sydney/marrickville/`, `/locations/sydney/merrylands/`, `/locations/sydney/moorebank/`, `/locations/sydney/narellan/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/oran-park/`, `/locations/sydney/parramatta/`, `/locations/sydney/penrith/`, `/locations/sydney/prestons/`, `/locations/sydney/randwick/`, `/locations/sydney/rockdale/`, `/locations/sydney/ryde/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sutherland/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/sydney-cbd/`, `/locations/sydney/western-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/garage-to-living-room-conversion/`, `/services/heritage-living-room-restorations/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-flooring-installation/`, `/services/living-room-interior-design/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-skylight-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-underfloor-heating/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/`, `/terms/` | get a free quote; request a quote; contact us |
| `/privacy-policy/` | `/`, `/contact-us/` | `/contact-us/` | privacy policy |
| `/terms/` | `/`, `/contact-us/` | `/contact-us/` | website terms |
| `/services/` | `/`, `/contact-us/`, `/locations/`, `/services/open-plan-living-renovation/`, `/services/dining-room-renovations/`, `/services/living-room-extension/`, `/services/garage-to-living-room-conversion/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-lighting-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-door-replacement/`, `/services/living-room-window-replacement/`, `/services/living-room-skylight-installation/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-underfloor-heating/`, `/services/living-room-interior-design/`, `/services/living-room-water-damage-restoration/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/` | `/`, `/about-us/`, `/blog/`, `/contact-us/`, `/locations/`, `/locations/sydney/austral/`, `/locations/sydney/bankstown/`, `/locations/sydney/blacktown/`, `/locations/sydney/camden/`, `/locations/sydney/campbelltown/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/castle-hill/`, `/locations/sydney/casula/`, `/locations/sydney/chatswood/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/fairfield/`, `/locations/sydney/hills-district/`, `/locations/sydney/hornsby/`, `/locations/sydney/hurstville/`, `/locations/sydney/ingleburn/`, `/locations/sydney/inner-west/`, `/locations/sydney/leppington/`, `/locations/sydney/liverpool/`, `/locations/sydney/manly/`, `/locations/sydney/marrickville/`, `/locations/sydney/merrylands/`, `/locations/sydney/moorebank/`, `/locations/sydney/narellan/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/oran-park/`, `/locations/sydney/parramatta/`, `/locations/sydney/penrith/`, `/locations/sydney/prestons/`, `/locations/sydney/randwick/`, `/locations/sydney/rockdale/`, `/locations/sydney/ryde/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sutherland/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/sydney-cbd/`, `/locations/sydney/western-sydney/`, `/projects/`, `/services/apartment-living-room-renovations/`, `/services/garage-to-living-room-conversion/`, `/services/heritage-living-room-restorations/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-flooring-installation/`, `/services/living-room-interior-design/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-skylight-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-underfloor-heating/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | all our services; full list of services |
| `/services/open-plan-living-renovation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-flooring-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-extension/`, `/blog/is-my-wall-load-bearing/`, `/blog/council-approval-for-renovations-nsw/` | `/`, `/blog/cosmetic-vs-full-living-room-renovation/`, `/blog/council-approval-for-renovations-nsw/`, `/blog/is-my-wall-load-bearing/`, `/services/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/` | open-plan living renovations; opening up your living and dining area |
| `/services/living-room-extension/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/open-plan-living-renovation/`, `/services/garage-to-living-room-conversion/`, `/services/living-room-skylight-installation/`, `/blog/council-approval-for-renovations-nsw/` | `/`, `/blog/council-approval-for-renovations-nsw/`, `/services/`, `/services/garage-to-living-room-conversion/`, `/services/open-plan-living-renovation/` | living room extensions; adding a family room |
| `/services/garage-to-living-room-conversion/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-extension/`, `/services/living-room-flooring-installation/`, `/services/living-room-window-replacement/`, `/blog/council-approval-for-renovations-nsw/` | `/`, `/services/`, `/services/living-room-extension/` | garage conversions; turning your garage into a living room |
| `/services/living-room-ceiling-renovation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-plastering/`, `/services/living-room-lighting-installation/`, `/blog/asbestos-in-home-renovations-nsw/` | `/`, `/blog/asbestos-in-home-renovations-nsw/`, `/blog/living-room-lighting-design-guide/`, `/services/`, `/services/heritage-living-room-restorations/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-plastering/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-skylight-installation/`, `/services/living-room-water-damage-restoration/` | ceiling renovations; replacing an old ceiling |
| `/services/living-room-popcorn-ceiling-removal/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/blog/asbestos-in-home-renovations-nsw/` | `/`, `/blog/asbestos-in-home-renovations-nsw/`, `/services/`, `/services/living-room-ceiling-renovation/` | popcorn ceiling removal; removing a textured ceiling |
| `/services/living-room-plastering/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-painting/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-water-damage-restoration/` | `/`, `/blog/asbestos-in-home-renovations-nsw/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-painting/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-water-damage-restoration/` | plastering; plaster and cornice repairs |
| `/services/living-room-painting/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-plastering/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-interior-design/` | `/`, `/services/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-interior-design/`, `/services/living-room-plastering/`, `/services/living-room-popcorn-ceiling-removal/` | living room painting; interior painting |
| `/services/living-room-feature-wall-installation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-painting/`, `/services/living-room-lighting-installation/`, `/blog/living-room-renovation-ideas/` | `/`, `/blog/living-room-renovation-ideas/`, `/services/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-tv-media-wall-installation/` | feature walls; a statement feature wall |
| `/services/living-room-tv-media-wall-installation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/` | `/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/` | TV and media walls; a built-in media wall |
| `/services/living-room-custom-cabinetry/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-interior-design/`, `/blog/living-room-renovation-ideas/` | `/`, `/blog/living-room-renovation-ideas/`, `/blog/luxury-living-room-materials/`, `/services/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-interior-design/`, `/services/living-room-tv-media-wall-installation/` | custom cabinetry; built-in storage and joinery |
| `/services/living-room-flooring-installation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-underfloor-heating/`, `/blog/best-flooring-for-living-rooms/`, `/blog/strata-renovation-approval-nsw/` | `/`, `/blog/best-flooring-for-living-rooms/`, `/blog/strata-renovation-approval-nsw/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/garage-to-living-room-conversion/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-underfloor-heating/`, `/services/living-room-water-damage-restoration/`, `/services/open-plan-living-renovation/` | flooring installation; new timber or hybrid floors |
| `/services/living-room-floor-sanding-polishing/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-flooring-installation/`, `/services/living-room-painting/`, `/blog/best-flooring-for-living-rooms/` | `/`, `/blog/best-flooring-for-living-rooms/`, `/services/`, `/services/heritage-living-room-restorations/`, `/services/living-room-flooring-installation/` | floor sanding and polishing; restoring your timber floors |
| `/services/living-room-lighting-installation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-skylight-installation/`, `/blog/living-room-lighting-design-guide/` | `/`, `/blog/living-room-lighting-design-guide/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-skylight-installation/`, `/services/open-plan-living-renovation/` | lighting installation; new downlights and feature lighting |
| `/services/living-room-fireplace-renovation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-underfloor-heating/` | `/`, `/services/`, `/services/heritage-living-room-restorations/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-underfloor-heating/` | fireplace renovations; a new feature fireplace |
| `/services/living-room-door-replacement/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | `/`, `/services/`, `/services/living-room-window-replacement/` | door replacement; new sliding or French doors |
| `/services/living-room-window-replacement/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-door-replacement/`, `/services/living-room-skylight-installation/`, `/services/living-room-curtains-blinds-shutters/` | `/`, `/services/`, `/services/garage-to-living-room-conversion/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-door-replacement/`, `/services/living-room-skylight-installation/` | window replacement; new double-glazed windows |
| `/services/living-room-skylight-installation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-window-replacement/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-lighting-installation/` | `/`, `/services/`, `/services/living-room-extension/`, `/services/living-room-lighting-installation/`, `/services/living-room-window-replacement/` | skylight installation; bringing in natural light from above |
| `/services/living-room-curtains-blinds-shutters/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-window-replacement/`, `/services/living-room-interior-design/` | `/`, `/services/`, `/services/living-room-interior-design/`, `/services/living-room-window-replacement/` | curtains, blinds and shutters; new window coverings |
| `/services/living-room-air-conditioning-installation/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-underfloor-heating/`, `/services/living-room-ceiling-renovation/` | `/`, `/services/`, `/services/living-room-underfloor-heating/` | air conditioning installation; keeping the room cool and warm |
| `/services/living-room-underfloor-heating/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-flooring-installation/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-fireplace-renovation/` | `/`, `/services/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-flooring-installation/` | underfloor heating; heated floors |
| `/services/living-room-interior-design/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-painting/`, `/blog/living-room-renovation-ideas/`, `/blog/luxury-living-room-materials/` | `/`, `/services/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-painting/` | interior design; planning the look and layout |
| `/services/living-room-water-damage-restoration/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-plastering/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-flooring-installation/` | `/`, `/services/`, `/services/living-room-plastering/` | water damage restoration; repairing water-damaged rooms |
| `/services/apartment-living-room-renovations/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-flooring-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-lighting-installation/`, `/blog/strata-renovation-approval-nsw/`, `/blog/apartment-vs-house-living-room-renovation/` | `/`, `/blog/apartment-vs-house-living-room-renovation/`, `/blog/strata-renovation-approval-nsw/`, `/services/` | apartment and strata renovations; renovating a unit living room |
| `/services/heritage-living-room-restorations/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-floor-sanding-polishing/`, `/blog/council-approval-for-renovations-nsw/`, `/blog/asbestos-in-home-renovations-nsw/` | `/`, `/blog/asbestos-in-home-renovations-nsw/`, `/blog/council-approval-for-renovations-nsw/`, `/services/` | heritage and period restorations; restoring a federation or terrace living room |
| `/services/dining-room-renovations/` | `/services/`, `/`, `/contact-us/`, `/projects/`, `/services/open-plan-living-renovation/`, `/services/living-room-flooring-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-custom-cabinetry/` | `/`, `/services/` | dining room renovations; updating your dining room |
| `/locations/` | `/`, `/contact-us/`, `/services/`, `/locations/sydney/western-sydney/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/hills-district/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/inner-west/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/st-george-and-sutherland-shire/` | `/`, `/contact-us/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/hills-district/`, `/locations/sydney/inner-west/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/western-sydney/`, `/projects/`, `/services/` | areas we service; see every area we cover |
| `/locations/sydney/western-sydney/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/parramatta/`, `/locations/sydney/blacktown/`, `/locations/sydney/penrith/`, `/locations/sydney/merrylands/`, `/locations/sydney/hills-district/`, `/locations/sydney/south-west-sydney/` | `/`, `/locations/`, `/locations/sydney/blacktown/`, `/locations/sydney/hills-district/`, `/locations/sydney/merrylands/`, `/locations/sydney/parramatta/`, `/locations/sydney/penrith/`, `/locations/sydney/south-west-sydney/` | Western Sydney renovations; our Western Sydney service area |
| `/locations/sydney/south-west-sydney/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/liverpool/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/campbelltown/`, `/locations/sydney/camden/`, `/locations/sydney/fairfield/`, `/locations/sydney/casula/`, `/locations/sydney/prestons/`, `/locations/sydney/moorebank/`, `/locations/sydney/oran-park/`, `/locations/sydney/leppington/`, `/locations/sydney/austral/`, `/locations/sydney/ingleburn/`, `/locations/sydney/narellan/`, `/locations/sydney/western-sydney/`, `/locations/sydney/canterbury-bankstown/` | `/`, `/locations/`, `/locations/sydney/austral/`, `/locations/sydney/camden/`, `/locations/sydney/campbelltown/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/casula/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/fairfield/`, `/locations/sydney/ingleburn/`, `/locations/sydney/leppington/`, `/locations/sydney/liverpool/`, `/locations/sydney/moorebank/`, `/locations/sydney/narellan/`, `/locations/sydney/oran-park/`, `/locations/sydney/prestons/`, `/locations/sydney/western-sydney/` | South West Sydney renovations; our South West Sydney service area |
| `/locations/sydney/hills-district/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/castle-hill/`, `/locations/sydney/western-sydney/`, `/locations/sydney/north-shore/` | `/`, `/locations/`, `/locations/sydney/castle-hill/`, `/locations/sydney/north-shore/`, `/locations/sydney/western-sydney/` | Hills District renovations; our Hills District service area |
| `/locations/sydney/sydney-cbd-and-city/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/sydney-cbd/`, `/locations/sydney/inner-west/`, `/locations/sydney/eastern-suburbs/` | `/`, `/locations/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/inner-west/`, `/locations/sydney/sydney-cbd/` | Sydney CBD and City renovations; our Sydney CBD and City service area |
| `/locations/sydney/inner-west/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/marrickville/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/canterbury-bankstown/` | `/`, `/locations/`, `/locations/sydney/marrickville/`, `/locations/sydney/sydney-cbd-and-city/` | Inner West renovations; our Inner West service area |
| `/locations/sydney/eastern-suburbs/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/randwick/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/st-george-and-sutherland-shire/` | `/`, `/locations/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/randwick/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sydney-cbd-and-city/` | Eastern Suburbs renovations; our Eastern Suburbs service area |
| `/locations/sydney/north-shore/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/chatswood/`, `/locations/sydney/hornsby/`, `/locations/sydney/ryde/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/hills-district/` | `/`, `/locations/`, `/locations/sydney/chatswood/`, `/locations/sydney/hills-district/`, `/locations/sydney/hornsby/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/ryde/` | North Shore renovations; our North Shore service area |
| `/locations/sydney/northern-beaches/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/manly/`, `/locations/sydney/north-shore/`, `/locations/sydney/eastern-suburbs/` | `/`, `/locations/`, `/locations/sydney/manly/`, `/locations/sydney/north-shore/` | Northern Beaches renovations; our Northern Beaches service area |
| `/locations/sydney/canterbury-bankstown/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/bankstown/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/` | `/`, `/locations/`, `/locations/sydney/bankstown/`, `/locations/sydney/inner-west/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/` | Canterbury-Bankstown renovations; our Canterbury-Bankstown service area |
| `/locations/sydney/st-george-and-sutherland-shire/` | `/locations/`, `/`, `/contact-us/`, `/services/`, `/projects/`, `/locations/sydney/hurstville/`, `/locations/sydney/rockdale/`, `/locations/sydney/sutherland/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/eastern-suburbs/` | `/`, `/locations/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/hurstville/`, `/locations/sydney/rockdale/`, `/locations/sydney/sutherland/` | St George and Sutherland Shire renovations; our St George and Sutherland Shire service area |
| `/locations/sydney/parramatta/` | `/locations/sydney/western-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/blacktown/` | `/locations/sydney/blacktown/`, `/locations/sydney/western-sydney/` | Parramatta living room renovations; renovating in Parramatta |
| `/locations/sydney/blacktown/` | `/locations/sydney/western-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/parramatta/`, `/locations/sydney/penrith/` | `/locations/sydney/parramatta/`, `/locations/sydney/penrith/`, `/locations/sydney/western-sydney/` | Blacktown living room renovations; renovating in Blacktown |
| `/locations/sydney/penrith/` | `/locations/sydney/western-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/blacktown/`, `/locations/sydney/merrylands/` | `/locations/sydney/blacktown/`, `/locations/sydney/merrylands/`, `/locations/sydney/western-sydney/` | Penrith living room renovations; renovating in Penrith |
| `/locations/sydney/merrylands/` | `/locations/sydney/western-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/penrith/` | `/locations/sydney/penrith/`, `/locations/sydney/western-sydney/` | Merrylands living room renovations; renovating in Merrylands |
| `/locations/sydney/liverpool/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/edmondson-park/` | `/locations/sydney/edmondson-park/`, `/locations/sydney/south-west-sydney/` | Liverpool living room renovations; renovating in Liverpool |
| `/locations/sydney/edmondson-park/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/liverpool/`, `/locations/sydney/campbelltown/` | `/locations/sydney/campbelltown/`, `/locations/sydney/liverpool/`, `/locations/sydney/south-west-sydney/` | Edmondson Park living room renovations; renovating in Edmondson Park |
| `/locations/sydney/campbelltown/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/camden/` | `/locations/sydney/camden/`, `/locations/sydney/edmondson-park/`, `/locations/sydney/south-west-sydney/` | Campbelltown living room renovations; renovating in Campbelltown |
| `/locations/sydney/camden/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/campbelltown/`, `/locations/sydney/fairfield/` | `/locations/sydney/campbelltown/`, `/locations/sydney/fairfield/`, `/locations/sydney/south-west-sydney/` | Camden living room renovations; renovating in Camden |
| `/locations/sydney/fairfield/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/camden/`, `/locations/sydney/casula/` | `/locations/sydney/camden/`, `/locations/sydney/casula/`, `/locations/sydney/south-west-sydney/` | Fairfield living room renovations; renovating in Fairfield |
| `/locations/sydney/casula/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/fairfield/`, `/locations/sydney/prestons/` | `/locations/sydney/fairfield/`, `/locations/sydney/prestons/`, `/locations/sydney/south-west-sydney/` | Casula living room renovations; renovating in Casula |
| `/locations/sydney/prestons/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/casula/`, `/locations/sydney/moorebank/` | `/locations/sydney/casula/`, `/locations/sydney/moorebank/`, `/locations/sydney/south-west-sydney/` | Prestons living room renovations; renovating in Prestons |
| `/locations/sydney/moorebank/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/prestons/`, `/locations/sydney/oran-park/` | `/locations/sydney/oran-park/`, `/locations/sydney/prestons/`, `/locations/sydney/south-west-sydney/` | Moorebank living room renovations; renovating in Moorebank |
| `/locations/sydney/oran-park/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/moorebank/`, `/locations/sydney/leppington/` | `/locations/sydney/leppington/`, `/locations/sydney/moorebank/`, `/locations/sydney/south-west-sydney/` | Oran Park living room renovations; renovating in Oran Park |
| `/locations/sydney/leppington/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/oran-park/`, `/locations/sydney/austral/` | `/locations/sydney/austral/`, `/locations/sydney/oran-park/`, `/locations/sydney/south-west-sydney/` | Leppington living room renovations; renovating in Leppington |
| `/locations/sydney/austral/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/leppington/`, `/locations/sydney/ingleburn/` | `/locations/sydney/ingleburn/`, `/locations/sydney/leppington/`, `/locations/sydney/south-west-sydney/` | Austral living room renovations; renovating in Austral |
| `/locations/sydney/ingleburn/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/austral/`, `/locations/sydney/narellan/` | `/locations/sydney/austral/`, `/locations/sydney/narellan/`, `/locations/sydney/south-west-sydney/` | Ingleburn living room renovations; renovating in Ingleburn |
| `/locations/sydney/narellan/` | `/locations/sydney/south-west-sydney/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/ingleburn/` | `/locations/sydney/ingleburn/`, `/locations/sydney/south-west-sydney/` | Narellan living room renovations; renovating in Narellan |
| `/locations/sydney/castle-hill/` | `/locations/sydney/hills-district/`, `/`, `/contact-us/`, `/services/` | `/locations/sydney/hills-district/` | Castle Hill living room renovations; renovating in Castle Hill |
| `/locations/sydney/sydney-cbd/` | `/locations/sydney/sydney-cbd-and-city/`, `/`, `/contact-us/`, `/services/` | `/locations/sydney/sydney-cbd-and-city/` | Sydney CBD living room renovations; renovating in Sydney CBD |
| `/locations/sydney/marrickville/` | `/locations/sydney/inner-west/`, `/`, `/contact-us/`, `/services/` | `/locations/sydney/inner-west/` | Marrickville living room renovations; renovating in Marrickville |
| `/locations/sydney/randwick/` | `/locations/sydney/eastern-suburbs/`, `/`, `/contact-us/`, `/services/` | `/locations/sydney/eastern-suburbs/` | Randwick living room renovations; renovating in Randwick |
| `/locations/sydney/chatswood/` | `/locations/sydney/north-shore/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/hornsby/` | `/locations/sydney/hornsby/`, `/locations/sydney/north-shore/` | Chatswood living room renovations; renovating in Chatswood |
| `/locations/sydney/hornsby/` | `/locations/sydney/north-shore/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/chatswood/`, `/locations/sydney/ryde/` | `/locations/sydney/chatswood/`, `/locations/sydney/north-shore/`, `/locations/sydney/ryde/` | Hornsby living room renovations; renovating in Hornsby |
| `/locations/sydney/ryde/` | `/locations/sydney/north-shore/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/hornsby/` | `/locations/sydney/hornsby/`, `/locations/sydney/north-shore/` | Ryde living room renovations; renovating in Ryde |
| `/locations/sydney/manly/` | `/locations/sydney/northern-beaches/`, `/`, `/contact-us/`, `/services/` | `/locations/sydney/northern-beaches/` | Manly living room renovations; renovating in Manly |
| `/locations/sydney/bankstown/` | `/locations/sydney/canterbury-bankstown/`, `/`, `/contact-us/`, `/services/` | `/locations/sydney/canterbury-bankstown/` | Bankstown living room renovations; renovating in Bankstown |
| `/locations/sydney/hurstville/` | `/locations/sydney/st-george-and-sutherland-shire/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/rockdale/` | `/locations/sydney/rockdale/`, `/locations/sydney/st-george-and-sutherland-shire/` | Hurstville living room renovations; renovating in Hurstville |
| `/locations/sydney/rockdale/` | `/locations/sydney/st-george-and-sutherland-shire/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/hurstville/`, `/locations/sydney/sutherland/` | `/locations/sydney/hurstville/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sutherland/` | Rockdale living room renovations; renovating in Rockdale |
| `/locations/sydney/sutherland/` | `/locations/sydney/st-george-and-sutherland-shire/`, `/`, `/contact-us/`, `/services/`, `/locations/sydney/rockdale/` | `/locations/sydney/rockdale/`, `/locations/sydney/st-george-and-sutherland-shire/` | Sutherland living room renovations; renovating in Sutherland |
| `/projects/` | `/`, `/services/`, `/locations/`, `/contact-us/` | `/`, `/about-us/`, `/blog/living-room-renovation-ideas/`, `/locations/sydney/canterbury-bankstown/`, `/locations/sydney/eastern-suburbs/`, `/locations/sydney/hills-district/`, `/locations/sydney/inner-west/`, `/locations/sydney/north-shore/`, `/locations/sydney/northern-beaches/`, `/locations/sydney/south-west-sydney/`, `/locations/sydney/st-george-and-sutherland-shire/`, `/locations/sydney/sydney-cbd-and-city/`, `/locations/sydney/western-sydney/`, `/services/apartment-living-room-renovations/`, `/services/garage-to-living-room-conversion/`, `/services/heritage-living-room-restorations/`, `/services/living-room-air-conditioning-installation/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-curtains-blinds-shutters/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-flooring-installation/`, `/services/living-room-interior-design/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-skylight-installation/`, `/services/living-room-tv-media-wall-installation/`, `/services/living-room-underfloor-heating/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | recent projects; before-and-after photos |
| `/blog/` | `/`, `/services/`, `/blog/living-room-renovation-timeline/`, `/blog/cosmetic-vs-full-living-room-renovation/`, `/blog/how-to-compare-renovation-quotes-sydney/`, `/blog/nsw-renovation-contract-checklist/`, `/blog/is-my-wall-load-bearing/`, `/blog/council-approval-for-renovations-nsw/`, `/blog/strata-renovation-approval-nsw/`, `/blog/apartment-vs-house-living-room-renovation/`, `/blog/best-flooring-for-living-rooms/`, `/blog/living-room-lighting-design-guide/`, `/blog/luxury-living-room-materials/`, `/blog/living-room-renovation-ideas/`, `/blog/asbestos-in-home-renovations-nsw/` | `/`, `/blog/apartment-vs-house-living-room-renovation/`, `/blog/asbestos-in-home-renovations-nsw/`, `/blog/best-flooring-for-living-rooms/`, `/blog/cosmetic-vs-full-living-room-renovation/`, `/blog/council-approval-for-renovations-nsw/`, `/blog/how-to-compare-renovation-quotes-sydney/`, `/blog/is-my-wall-load-bearing/`, `/blog/living-room-lighting-design-guide/`, `/blog/living-room-renovation-ideas/`, `/blog/living-room-renovation-timeline/`, `/blog/luxury-living-room-materials/`, `/blog/nsw-renovation-contract-checklist/`, `/blog/strata-renovation-approval-nsw/` | renovation guides; homeowner guides |
| `/blog/living-room-renovation-timeline/` | `/blog/` (breadcrumb), `/services/living-room-ceiling-renovation/`, `/services/open-plan-living-renovation/`, `/services/living-room-popcorn-ceiling-removal/`, `/#cost`, quote form; related cards: open-plan, ceiling, extension | `/blog/`, `/`, `/services/open-plan-living-renovation/` | living room renovation timeline / how long a living room renovation takes |
| `/blog/cosmetic-vs-full-living-room-renovation/` | `/blog/`, `/`, `/services/open-plan-living-renovation/`, `/contact-us/` | `/blog/`, `/blog/living-room-renovation-timeline/` | refresh or full renovation |
| `/blog/how-to-compare-renovation-quotes-sydney/` | `/blog/`, `/`, `/blog/nsw-renovation-contract-checklist/`, `/contact-us/` | `/blog/`, `/blog/nsw-renovation-contract-checklist/` | comparing quotes properly |
| `/blog/nsw-renovation-contract-checklist/` | `/blog/`, `/`, `/about-us/`, `/blog/how-to-compare-renovation-quotes-sydney/`, `/contact-us/` | `/about-us/`, `/blog/`, `/blog/how-to-compare-renovation-quotes-sydney/` | renovation contract checklist |
| `/blog/is-my-wall-load-bearing/` | `/blog/`, `/`, `/services/open-plan-living-renovation/`, `/blog/council-approval-for-renovations-nsw/`, `/contact-us/` | `/blog/`, `/services/open-plan-living-renovation/` | checking a load-bearing wall |
| `/blog/council-approval-for-renovations-nsw/` | `/blog/`, `/`, `/services/open-plan-living-renovation/`, `/services/living-room-extension/`, `/services/heritage-living-room-restorations/`, `/contact-us/` | `/blog/`, `/blog/is-my-wall-load-bearing/`, `/services/garage-to-living-room-conversion/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extension/`, `/services/open-plan-living-renovation/` | when council approval is needed |
| `/blog/strata-renovation-approval-nsw/` | `/blog/`, `/`, `/services/apartment-living-room-renovations/`, `/services/living-room-flooring-installation/`, `/blog/apartment-vs-house-living-room-renovation/`, `/contact-us/` | `/blog/`, `/blog/apartment-vs-house-living-room-renovation/`, `/blog/best-flooring-for-living-rooms/`, `/services/apartment-living-room-renovations/`, `/services/living-room-flooring-installation/` | getting strata approval |
| `/blog/apartment-vs-house-living-room-renovation/` | `/blog/`, `/`, `/services/apartment-living-room-renovations/`, `/blog/strata-renovation-approval-nsw/`, `/contact-us/` | `/blog/`, `/blog/strata-renovation-approval-nsw/`, `/services/apartment-living-room-renovations/` | apartment vs house differences |
| `/blog/best-flooring-for-living-rooms/` | `/blog/`, `/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-sanding-polishing/`, `/blog/strata-renovation-approval-nsw/`, `/contact-us/` | `/blog/`, `/services/living-room-floor-sanding-polishing/`, `/services/living-room-flooring-installation/` | comparing flooring types |
| `/blog/living-room-lighting-design-guide/` | `/blog/`, `/`, `/services/living-room-lighting-installation/`, `/services/living-room-ceiling-renovation/`, `/contact-us/` | `/blog/`, `/services/living-room-lighting-installation/` | planning layered lighting |
| `/blog/luxury-living-room-materials/` | `/blog/`, `/`, `/services/living-room-custom-cabinetry/`, `/contact-us/` | `/blog/`, `/services/living-room-interior-design/` | choosing premium materials |
| `/blog/living-room-renovation-ideas/` | `/blog/`, `/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-feature-wall-installation/`, `/projects/`, `/contact-us/` | `/blog/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-interior-design/` | design ideas for your lounge |
| `/blog/asbestos-in-home-renovations-nsw/` | `/blog/`, `/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-popcorn-ceiling-removal/`, `/services/living-room-plastering/`, `/services/heritage-living-room-restorations/`, `/contact-us/` | `/blog/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-popcorn-ceiling-removal/` | asbestos risks in older homes |

## 7. Publishing order

Batch 1 (with the homepage): items 1-6. Then one page a day in this order. On each publish day add the page's links in and out (section 6) and update `sitemap.xml`.

1. `/about-us/` (About us)
2. `/contact-us/` (Contact and free quote (the one quote form))
3. `/services/` (Services hub)
4. `/locations/` (Locations hub)
5. `/projects/` (Projects and before-after gallery)
6. `/services/open-plan-living-renovation/` (Open-plan living renovation)
7. `/services/living-room-extension/` (Living room extension)
8. `/services/garage-to-living-room-conversion/` (Garage-to-living room conversion)
9. `/services/living-room-ceiling-renovation/` (Ceiling renovation)
10. `/services/living-room-popcorn-ceiling-removal/` (Popcorn ceiling removal)
11. `/services/living-room-plastering/` (Plastering)
12. `/services/living-room-painting/` (Painting)
13. `/services/living-room-feature-wall-installation/` (Feature wall installation)
14. `/locations/sydney/south-west-sydney/` (Living room renovations South West Sydney)
15. `/locations/sydney/western-sydney/` (Living room renovations Western Sydney)
16. `/services/living-room-tv-media-wall-installation/` (TV and media wall installation)
17. `/services/living-room-custom-cabinetry/` (Custom cabinetry)
18. `/services/living-room-flooring-installation/` (Flooring installation)
19. `/services/living-room-floor-sanding-polishing/` (Floor sanding and polishing)
20. `/services/living-room-lighting-installation/` (Lighting installation)
21. `/services/living-room-fireplace-renovation/` (Fireplace renovation)
22. `/services/living-room-door-replacement/` (Door replacement)
23. `/services/living-room-window-replacement/` (Window replacement)
24. `/locations/sydney/hills-district/` (Living room renovations Hills District)
25. `/locations/sydney/sydney-cbd-and-city/` (Living room renovations Sydney CBD and City)
26. `/locations/sydney/inner-west/` (Living room renovations Inner West)
27. `/locations/sydney/eastern-suburbs/` (Living room renovations Eastern Suburbs)
28. `/locations/sydney/north-shore/` (Living room renovations North Shore)
29. `/locations/sydney/northern-beaches/` (Living room renovations Northern Beaches)
30. `/locations/sydney/canterbury-bankstown/` (Living room renovations Canterbury-Bankstown)
31. `/locations/sydney/st-george-and-sutherland-shire/` (Living room renovations St George and Sutherland Shire)
32. `/services/living-room-skylight-installation/` (Skylight installation)
33. `/services/living-room-curtains-blinds-shutters/` (Curtains, blinds and shutters)
34. `/services/living-room-air-conditioning-installation/` (Air conditioning installation)
35. `/services/living-room-underfloor-heating/` (Underfloor heating)
36. `/services/living-room-interior-design/` (Interior design)
37. `/services/living-room-water-damage-restoration/` (Water damage restoration)
38. `/services/apartment-living-room-renovations/` (Apartment and strata living room renovations)
39. `/services/heritage-living-room-restorations/` (Heritage and period living room restorations)
39a. `/services/dining-room-renovations/` (Dining room renovations)
40. `/locations/sydney/parramatta/` (Living room renovations Parramatta)
41. `/locations/sydney/blacktown/` (Living room renovations Blacktown)
42. `/locations/sydney/penrith/` (Living room renovations Penrith)
43. `/locations/sydney/merrylands/` (Living room renovations Merrylands)
44. `/locations/sydney/liverpool/` (Living room renovations Liverpool)
45. `/locations/sydney/edmondson-park/` (Living room renovations Edmondson Park)
46. `/locations/sydney/campbelltown/` (Living room renovations Campbelltown)
47. `/locations/sydney/camden/` (Living room renovations Camden)
48. `/locations/sydney/fairfield/` (Living room renovations Fairfield)
49. `/locations/sydney/castle-hill/` (Living room renovations Castle Hill)
50. `/locations/sydney/sydney-cbd/` (Living room renovations Sydney CBD)
51. `/locations/sydney/marrickville/` (Living room renovations Marrickville)
52. `/locations/sydney/randwick/` (Living room renovations Randwick)
53. `/locations/sydney/chatswood/` (Living room renovations Chatswood)
54. `/locations/sydney/hornsby/` (Living room renovations Hornsby)
55. `/locations/sydney/ryde/` (Living room renovations Ryde)
56. `/locations/sydney/manly/` (Living room renovations Manly)
57. `/locations/sydney/bankstown/` (Living room renovations Bankstown)
58. `/locations/sydney/hurstville/` (Living room renovations Hurstville)
59. `/locations/sydney/rockdale/` (Living room renovations Rockdale)
60. `/locations/sydney/sutherland/` (Living room renovations Sutherland)
61. `/blog/` (Blog hub)
62. `/blog/living-room-renovation-timeline/` (How long a living room renovation takes)
63. `/blog/cosmetic-vs-full-living-room-renovation/` (Cosmetic refresh vs full renovation)
64. `/blog/how-to-compare-renovation-quotes-sydney/` (How to compare renovation quotes)
65. `/blog/nsw-renovation-contract-checklist/` (NSW renovation contract checklist)
66. `/blog/is-my-wall-load-bearing/` (How to tell if a wall is load bearing)
67. `/blog/council-approval-for-renovations-nsw/` (Council approval for renovations in NSW)
68. `/blog/strata-renovation-approval-nsw/` (Strata renovation approval in NSW)
69. `/blog/apartment-vs-house-living-room-renovation/` (Renovating an apartment vs a house)
70. `/blog/best-flooring-for-living-rooms/` (Best flooring for living rooms)
71. `/blog/living-room-lighting-design-guide/` (Living room lighting design)
72. `/blog/luxury-living-room-materials/` (Luxury living room materials)
73. `/blog/living-room-renovation-ideas/` (Living room renovation ideas)
74. `/blog/asbestos-in-home-renovations-nsw/` (Asbestos in older Sydney homes)
75. `/locations/sydney/casula/` (Living room renovations Casula)
76. `/locations/sydney/prestons/` (Living room renovations Prestons)
77. `/locations/sydney/moorebank/` (Living room renovations Moorebank)
78. `/locations/sydney/oran-park/` (Living room renovations Oran Park)
79. `/locations/sydney/leppington/` (Living room renovations Leppington)
80. `/locations/sydney/austral/` (Living room renovations Austral)
81. `/locations/sydney/ingleburn/` (Living room renovations Ingleburn)
82. `/locations/sydney/narellan/` (Living room renovations Narellan)
83. `/privacy-policy/` (Privacy policy)
84. `/terms/` (Website terms)
