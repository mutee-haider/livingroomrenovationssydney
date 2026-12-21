# Site structure and internal link plan: Living Room Renovations Sydney

Built with the seo-content-writing-skill (Section 20 new-site build, Section 11 architecture, 10.2 cannibalization) from the client's brief and the research sheet Mutee pasted (59 columns: SERP and competitor analysis, content gap analysis, Koray blueprint, 4,100+ keyword rows with tier/cluster/intent/priority, Sydney SA4/LGA location table).

**Status:** structure and link plan only. Every page is a folder with a blank `index.html` (clean URLs). No page content and no form code yet.

## 1. Folder tree

```
livingroomrenovationssydney/
├── about/
│   └── index.html
├── areas/
│   ├── canterbury-bankstown/
│   │   ├── bankstown/
│   │   │   └── index.html
│   │   └── index.html
│   ├── eastern-suburbs/
│   │   ├── randwick/
│   │   │   └── index.html
│   │   └── index.html
│   ├── hills-district/
│   │   ├── castle-hill/
│   │   │   └── index.html
│   │   └── index.html
│   ├── inner-west/
│   │   ├── marrickville/
│   │   │   └── index.html
│   │   └── index.html
│   ├── north-shore/
│   │   ├── chatswood/
│   │   │   └── index.html
│   │   ├── hornsby/
│   │   │   └── index.html
│   │   ├── ryde/
│   │   │   └── index.html
│   │   └── index.html
│   ├── northern-beaches/
│   │   ├── manly/
│   │   │   └── index.html
│   │   └── index.html
│   ├── south-west-sydney/
│   │   ├── austral/
│   │   │   └── index.html
│   │   ├── camden/
│   │   │   └── index.html
│   │   ├── campbelltown/
│   │   │   └── index.html
│   │   ├── casula/
│   │   │   └── index.html
│   │   ├── edmondson-park/
│   │   │   └── index.html
│   │   ├── fairfield/
│   │   │   └── index.html
│   │   ├── ingleburn/
│   │   │   └── index.html
│   │   ├── leppington/
│   │   │   └── index.html
│   │   ├── liverpool/
│   │   │   └── index.html
│   │   ├── moorebank/
│   │   │   └── index.html
│   │   ├── narellan/
│   │   │   └── index.html
│   │   ├── oran-park/
│   │   │   └── index.html
│   │   ├── prestons/
│   │   │   └── index.html
│   │   └── index.html
│   ├── st-george-and-sutherland-shire/
│   │   ├── hurstville/
│   │   │   └── index.html
│   │   ├── rockdale/
│   │   │   └── index.html
│   │   ├── sutherland/
│   │   │   └── index.html
│   │   └── index.html
│   ├── sydney-cbd-and-city/
│   │   ├── sydney-cbd/
│   │   │   └── index.html
│   │   └── index.html
│   ├── western-sydney/
│   │   ├── blacktown/
│   │   │   └── index.html
│   │   ├── merrylands/
│   │   │   └── index.html
│   │   ├── parramatta/
│   │   │   └── index.html
│   │   ├── penrith/
│   │   │   └── index.html
│   │   └── index.html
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
├── contact/
│   └── index.html
├── docs/
│   ├── research/
│   │   └── seo-research-sheet.tsv
│   ├── skills/   (SEO skill files)
│   └── SITE-STRUCTURE.md
├── guides/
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
├── living-room-renovation-cost-sydney/
│   └── index.html
├── privacy-policy/
│   └── index.html
├── projects/
│   └── index.html
├── services/
│   ├── apartment-living-room-renovations/
│   │   └── index.html
│   ├── heritage-living-room-restorations/
│   │   └── index.html
│   ├── living-room-ceiling-renovation/
│   │   └── index.html
│   ├── living-room-custom-cabinetry/
│   │   └── index.html
│   ├── living-room-door-replacement/
│   │   └── index.html
│   ├── living-room-electrical-upgrades/
│   │   └── index.html
│   ├── living-room-extension/
│   │   └── index.html
│   ├── living-room-feature-wall-installation/
│   │   └── index.html
│   ├── living-room-fireplace-renovation/
│   │   └── index.html
│   ├── living-room-floor-tiling/
│   │   └── index.html
│   ├── living-room-flooring-installation/
│   │   └── index.html
│   ├── living-room-insulation-installation/
│   │   └── index.html
│   ├── living-room-lighting-installation/
│   │   └── index.html
│   ├── living-room-painting/
│   │   └── index.html
│   ├── living-room-plastering/
│   │   └── index.html
│   ├── living-room-structural-repairs/
│   │   └── index.html
│   ├── living-room-wall-removal/
│   │   └── index.html
│   ├── living-room-wall-renovation/
│   │   └── index.html
│   ├── living-room-water-damage-restoration/
│   │   └── index.html
│   ├── living-room-window-replacement/
│   │   └── index.html
│   ├── luxury-living-room-renovations/
│   │   └── index.html
│   ├── open-plan-living-renovation/
│   │   └── index.html
│   ├── small-living-room-renovations/
│   │   └── index.html
│   └── index.html
├── terms/
│   └── index.html
├── 404.html
├── index.html
├── robots.txt
└── sitemap.xml
```

## 2. Business facts (client-confirmed)

| Item | Value |
|---|---|
| Brand | Living Room Renovations Sydney |
| Email (form + CTA) | livingroomrenovationssydney@gmail.com |
| Base | South West Sydney |
| Phone, ABN, licence no. | [BUSINESS TO CONFIRM] |
| Price: refresh | about $6,000 to $15,000+ (some quotes near $20,000 for paint, flooring and lighting) |
| Price: structural / premium | $50,000 to $100,000+ when opening walls, adding custom joinery or a feature fireplace |
| Services | 23: the 19 image-folder services + apartment/strata + heritage (confirmed) + luxury + small (from keyword research) |
| Areas | 10 regions, 21 starting suburbs, then 8 more South West suburbs near the base |

### Quote form spec (one form, on `/contact/#quote-form`)
- Every CTA on the site links to this one form. Sends to livingroomrenovationssydney@gmail.com.
- Fields: name, phone, email, suburb, **service** (dropdown with all 23 services + "Not sure yet / several"), **budget** (select: $6,000+ / $15,000+ / $20,000+ / $35,000+ / $50,000+ / $100,000+), project details, optional photos.
- **Header CTA (every page): "Discuss My Project"**, a button linking to `/contact/#quote-form`.
- **Every other CTA also links to `/contact/#quote-form`.** No CTA goes anywhere else (no mailto, no separate quote page). Wording by placement:
  - Hero button: "Get My Renovation Quote"
  - Mid-page after pricing or process: "Discuss My Renovation Project"
  - Final CTA block on every page: "Discuss My Project" + secondary "Get My Renovation Quote"
  - Cost page: "Price My Project"
  - Area pages: "Discuss My Renovation Project in [Area]"
  - Guides: one soft in-text CTA: "Discuss My Project"
  - Projects: "Plan My Living Room Renovation"
- On `/contact/` itself the header button scrolls to the form; the form's submit button reads "Get My Renovation Quote".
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
- **Services hub and areas hub** are navigational lists, not keyword pages.
- **Luxury** and **small** service pages own their modifier only ("luxury living room renovations Sydney", "small living room renovations Sydney") and link to the homepage.
- **Cost page** owns all cost, price and budget queries; the homepage keeps a short price summary that links to it.
- **Split pairs, each page stays on its side:** wall removal (the structural act) vs open-plan renovation (the whole redesign); flooring installation (timber, hybrid) vs floor tiling; ceiling renovation vs plastering vs wall renovation vs feature walls; lighting installation vs electrical upgrades; structural repairs vs water damage; apartment service (hire) vs strata guide (approval how-to) vs apartment-vs-house guide (comparison).
- **Decided:** Ryde stays under North Shore, as the client listed it (the page copy can say "Ryde and the Northern Districts"). The Sydney CBD and City region covers the wider inner city, so it doesn't compete with the Sydney CBD suburb page.
- **Regions vs suburbs:** each region owns "living room renovations [Region]"; each suburb owns its own name. The Sydney CBD suburb page owns "Sydney CBD"; the Sydney CBD and City region owns the wider inner city (Surry Hills, Pyrmont, Redfern, Glebe). Sutherland (suburb) vs St George and Sutherland Shire (region), and Bankstown vs Canterbury-Bankstown, follow the same rule.
- **Suburb pages** must carry real local detail (housing stock, council, strata mix, real jobs). A suburb page that would only swap the name is not published.
- **Guides** are informational and each links up to one commercial parent.
- **Case studies** go at `/projects/[suburb]-[project-type]/` when Mutee sends project images.

## 4. Page count

- Homepage (brand + main service + Sydney): 1
- About / trust: 1
- Contact / conversion: 1
- Legal: 2
- Cost / pricing page: 1
- Service hub: 1
- Service: 23
- Location hub: 1
- Region page: 10
- Suburb page: 29
- Portfolio hub: 1
- Guides hub: 1
- Guide (informational): 13
- **Total: 85 pages**

## 5. Page register (URL, parent, owned keyword cluster)

| # | URL | Page | Type | Parent | Owns (primary) | Secondary / tertiary | Keep off this page | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | `/` | Homepage | Homepage (brand + main service + Sydney) | `-` | living room renovations Sydney | living room renovation Sydney; lounge room renovations Sydney; Sydney living room renovations; living area renovations Sydney; living room remodelling Sydney; living room renovators Sydney; living room renovation builders Sydney | No single region, suburb or sub-service as a main topic. Cost: short summary + link to the cost page. Tool data from Mutee: KD 63, ~1.3K/month. | - |
| 2 | `/about/` | About us | About / trust | `/` | about Living Room Renovations Sydney (brand) | who we are; licensed renovation builder Sydney [licence no. to confirm]; South West Sydney based | No service or suburb targeting. | - |
| 3 | `/contact/` | Contact and free quote (the one quote form) | Contact / conversion | `/` | living room renovation quote Sydney | free living room renovation quote; book a site inspection; contact Living Room Renovations Sydney | Every CTA on the site links here (#quote-form). | - |
| 4 | `/privacy-policy/` | Privacy policy | Legal | `/` | none (privacy utility page) | - | Footer only. | - |
| 5 | `/terms/` | Website terms | Legal | `/` | none (terms utility page) | - | Footer only. | - |
| 6 | `/living-room-renovation-cost-sydney/` | Living room renovation cost Sydney | Cost / pricing page | `/` | living room renovation cost Sydney | how much does a living room renovation cost in Sydney; lounge room renovation cost Sydney; cost to renovate a living room; living room renovation cost breakdown | Owns every cost/price/budget query. Client ranges: refresh $6k-$15k+ (some near $20k for paint, flooring, lighting); $50k-$100k+ for walls, custom joinery, feature fireplace. | - |
| 7 | `/services/` | Services hub | Service hub | `/` | our living room services (navigational) | list of every service with one line each | Not a keyword page: homepage owns 'living room renovation services Sydney'. | - |
| 8 | `/services/open-plan-living-renovation/` | Open-plan living renovation | Service | `/services/` | open plan living renovation Sydney | open plan living renovations Sydney; living and dining room renovations Sydney; kitchen and living room renovation Sydney; open plan conversion builder Sydney | Homepage owns 'living room renovations Sydney'. Taking the wall out (structural act) = wall removal page. | Images: assets/images/services/open-plan-living-renovation/ |
| 9 | `/services/living-room-wall-removal/` | Wall removal | Service | `/services/` | wall removal Sydney | load bearing wall removal Sydney; remove wall between kitchen and living room; non load bearing wall removal cost Sydney; structural engineer wall removal | Homepage owns 'living room renovations Sydney'. 'Is my wall load bearing' = guide; whole open-plan redesign = open-plan page. | Images: assets/images/services/living-room-wall-removal/ |
| 10 | `/services/living-room-wall-renovation/` | Wall renovation | Service | `/services/` | living room wall renovation Sydney | wall relining; replace old walls; wall resurfacing | Homepage owns 'living room renovations Sydney'. Decorative panels = feature wall; patch repairs = plastering. | Images: assets/images/services/living-room-wall-renovation/ |
| 11 | `/services/living-room-feature-wall-installation/` | Feature wall installation | Service | `/services/` | feature wall installation Sydney | VJ panelling; timber slat wall; stone feature wall; TV feature wall | Homepage owns 'living room renovations Sydney'. Built-in cabinetry and TV units = custom cabinetry. | Images: assets/images/services/living-room-feature-wall-installation/ |
| 12 | `/services/living-room-custom-cabinetry/` | Custom cabinetry and TV units | Service | `/services/` | custom cabinetry Sydney | built in TV unit Sydney; custom TV cabinetry cost Sydney; living room joinery; built-in storage | Homepage owns 'living room renovations Sydney'. Ideas content = ideas guide. | Images: assets/images/services/living-room-custom-cabinetry/ |
| 13 | `/services/living-room-flooring-installation/` | Flooring installation | Service | `/services/` | flooring installation Sydney | timber flooring living room; hybrid flooring installers Sydney; floor sanding and polishing; acoustic underlay | Homepage owns 'living room renovations Sydney'. Tiles = floor tiling page; 'best flooring' comparison = guide. | Images: assets/images/services/living-room-flooring-installation/ |
| 14 | `/services/living-room-floor-tiling/` | Floor tiling | Service | `/services/` | floor tiling Sydney | living room floor tiles; porcelain floor tiling; tile installation | Homepage owns 'living room renovations Sydney'. Timber, hybrid, laminate = flooring installation. | Images: assets/images/services/living-room-floor-tiling/ |
| 15 | `/services/living-room-ceiling-renovation/` | Ceiling renovation | Service | `/services/` | ceiling renovation Sydney | living room ceiling replacement cost Sydney; raked or coffered ceiling; bulkheads; cornice installation | Homepage owns 'living room renovations Sydney'. Patch repairs = plastering. | Images: assets/images/services/living-room-ceiling-renovation/ |
| 16 | `/services/living-room-plastering/` | Plastering | Service | `/services/` | plastering Sydney living room | living room plastering cost Sydney; plaster and cornice repair; skim coating; patching cracks | Homepage owns 'living room renovations Sydney'. Full ceiling = ceiling page; full walls = wall renovation. | Images: assets/images/services/living-room-plastering/ |
| 17 | `/services/living-room-painting/` | Painting | Service | `/services/` | living room painting Sydney | living room painting price Sydney; interior painting; ceiling painting; colour selection | Homepage owns 'living room renovations Sydney'. Generic 'painters Sydney' is a different business type. | Images: assets/images/services/living-room-painting/ |
| 18 | `/services/living-room-lighting-installation/` | Lighting installation | Service | `/services/` | living room lighting installation Sydney | cost of living room downlights Sydney; pendant and feature lighting; LED strip lighting; dimmers | Homepage owns 'living room renovations Sydney'. Power, data, switchboard = electrical; lighting design how-to = guide. | Images: assets/images/services/living-room-lighting-installation/ |
| 19 | `/services/living-room-electrical-upgrades/` | Electrical upgrades | Service | `/services/` | living room electrical upgrades Sydney | power points installation; switchboard upgrade; data and TV points; rewiring | Homepage owns 'living room renovations Sydney'. Light fittings = lighting installation. | Images: assets/images/services/living-room-electrical-upgrades/ |
| 20 | `/services/living-room-fireplace-renovation/` | Fireplace renovation | Service | `/services/` | fireplace renovation Sydney | fireplace makeover; gas fireplace installation Sydney; feature fireplace; fireplace removal | Homepage owns 'living room renovations Sydney'. - | Images: assets/images/services/living-room-fireplace-renovation/ |
| 21 | `/services/living-room-window-replacement/` | Window replacement | Service | `/services/` | window replacement Sydney | double glazed windows Sydney; aluminium and timber window replacement; bay windows | Homepage owns 'living room renovations Sydney'. Doors = door replacement. | Images: assets/images/services/living-room-window-replacement/ |
| 22 | `/services/living-room-door-replacement/` | Door replacement | Service | `/services/` | door replacement Sydney | sliding door replacement; French doors; bi-fold doors; widen doorway between living and dining | Homepage owns 'living room renovations Sydney'. Windows = window replacement. | Images: assets/images/services/living-room-door-replacement/ |
| 23 | `/services/living-room-insulation-installation/` | Insulation installation | Service | `/services/` | insulation installation Sydney | wall insulation; ceiling insulation batts; acoustic insulation living room | Homepage owns 'living room renovations Sydney'. - | Images: assets/images/services/living-room-insulation-installation/ |
| 24 | `/services/living-room-structural-repairs/` | Structural repairs | Service | `/services/` | structural repairs Sydney | cracked wall repair; sagging floor repair; subfloor and bearer repairs; beam replacement | Homepage owns 'living room renovations Sydney'. Planned wall removal = wall removal. | Images: assets/images/services/living-room-structural-repairs/ |
| 25 | `/services/living-room-water-damage-restoration/` | Water damage restoration | Service | `/services/` | water damage restoration Sydney | water damaged ceiling repair; flood damaged floor replacement; repairs after a leak | Homepage owns 'living room renovations Sydney'. Frame as rebuild after water damage unless emergency drying is offered. | Images: assets/images/services/living-room-water-damage-restoration/ |
| 26 | `/services/living-room-extension/` | Living room extension | Service | `/services/` | living room extension Sydney | family room extension; rear living extension; is it cheaper to renovate or extend a living room | Homepage owns 'living room renovations Sydney'. Approval how-to = council guide. | Images: assets/images/services/living-room-extension/ |
| 27 | `/services/apartment-living-room-renovations/` | Apartment and strata living room renovations | Service | `/services/` | apartment living room renovations Sydney | strata living room renovations Sydney; unit living room renovation; cost to renovate a strata apartment living room | Homepage owns 'living room renovations Sydney'. Strata approval how-to = strata guide. | No images yet |
| 28 | `/services/heritage-living-room-restorations/` | Heritage and period living room restorations | Service | `/services/` | heritage living room renovations Sydney | federation home living room renovation; terrace house living room renovations Sydney; californian bungalow living room; period cornice restoration | Homepage owns 'living room renovations Sydney'. Approval how-to = council guide. | No images yet |
| 29 | `/services/luxury-living-room-renovations/` | Luxury living room renovations | Service | `/services/` | luxury living room renovations Sydney | high end living room renovations Sydney; premium lounge room renovations Sydney; bespoke living room renovations; designer living room renovations Sydney | Homepage owns 'living room renovations Sydney'. Never the bare 'living room renovations Sydney' (homepage). Use the luxury image sets. | No images yet |
| 30 | `/services/small-living-room-renovations/` | Small living room renovations | Service | `/services/` | small living room renovations Sydney | compact living room renovations Sydney; small lounge room renovations; budget living room renovations Sydney; affordable living room makeover Sydney | Homepage owns 'living room renovations Sydney'. Never the bare 'living room renovations Sydney' (homepage). Small-space ideas = ideas guide. | No images yet |
| 31 | `/areas/` | Service areas hub | Location hub | `/` | areas we service across Sydney (navigational) | map + 10 regions + suburb list | Not a keyword page: 'Sydney' terms stay on the homepage. | - |
| 32 | `/areas/western-sydney/` | Living room renovations Western Sydney | Region page | `/areas/` | living room renovations Western Sydney | lounge room renovations Western Sydney; renovation builders Western Sydney; local examples: Parramatta, Blacktown, Penrith, Merrylands, Westmead, Mount Druitt, St Marys | Only this region; its suburb pages own their own names. | - |
| 33 | `/areas/south-west-sydney/` | Living room renovations South West Sydney | Region page | `/areas/` | living room renovations South West Sydney | lounge room renovations South West Sydney; renovation builders South West Sydney; local examples: Liverpool, Campbelltown, Camden, Fairfield, Casula, Narellan, Oran Park | Only this region; its suburb pages own their own names. | - |
| 34 | `/areas/hills-district/` | Living room renovations Hills District | Region page | `/areas/` | living room renovations Hills District | lounge room renovations Hills District; renovation builders Hills District; local examples: Castle Hill, Baulkham Hills, Kellyville, Rouse Hill, Bella Vista | Only this region; its suburb pages own their own names. | - |
| 35 | `/areas/sydney-cbd-and-city/` | Living room renovations Sydney CBD and City | Region page | `/areas/` | living room renovations City of Sydney (inner city) | lounge room renovations Sydney CBD and City; renovation builders Sydney CBD and City; local examples: City of Sydney area: Surry Hills, Pyrmont, Ultimo, Redfern, Glebe, Waterloo | Suburb page /areas/sydney-cbd-and-city/sydney-cbd/ owns 'Sydney CBD'; this page owns the wider inner city. | - |
| 36 | `/areas/inner-west/` | Living room renovations Inner West | Region page | `/areas/` | living room renovations Inner West | lounge room renovations Inner West; renovation builders Inner West; local examples: Marrickville, Newtown, Leichhardt, Balmain, Ashfield, Dulwich Hill, Annandale | Only this region; its suburb pages own their own names. | - |
| 37 | `/areas/eastern-suburbs/` | Living room renovations Eastern Suburbs | Region page | `/areas/` | living room renovations Eastern Suburbs | lounge room renovations Eastern Suburbs; renovation builders Eastern Suburbs; local examples: Randwick, Coogee, Maroubra, Bondi, Bronte, Double Bay, Paddington | Only this region; its suburb pages own their own names. | - |
| 38 | `/areas/north-shore/` | Living room renovations North Shore | Region page | `/areas/` | living room renovations North Shore | lounge room renovations North Shore; renovation builders North Shore; local examples: Chatswood, Hornsby, Ryde, Lane Cove, Pymble, North Sydney, Mosman | Only this region; its suburb pages own their own names. Ryde stays here as the client listed it (decided); copy can say Ryde and the Northern Districts. | - |
| 39 | `/areas/northern-beaches/` | Living room renovations Northern Beaches | Region page | `/areas/` | living room renovations Northern Beaches | lounge room renovations Northern Beaches; renovation builders Northern Beaches; local examples: Manly, Dee Why, Mona Vale, Narrabeen, Avalon Beach, Brookvale | Only this region; its suburb pages own their own names. | - |
| 40 | `/areas/canterbury-bankstown/` | Living room renovations Canterbury-Bankstown | Region page | `/areas/` | living room renovations Canterbury-Bankstown | lounge room renovations Canterbury-Bankstown; renovation builders Canterbury-Bankstown; local examples: Bankstown, Campsie, Lakemba, Punchbowl, Revesby, Padstow | Only this region; its suburb pages own their own names. | - |
| 41 | `/areas/st-george-and-sutherland-shire/` | Living room renovations St George and Sutherland Shire | Region page | `/areas/` | living room renovations St George and Sutherland Shire | lounge room renovations St George and Sutherland Shire; renovation builders St George and Sutherland Shire; local examples: Hurstville, Rockdale, Kogarah, Sutherland, Cronulla, Miranda, Caringbah | Only this region; its suburb pages own their own names. | - |
| 42 | `/areas/western-sydney/parramatta/` | Living room renovations Parramatta | Suburb page | `/areas/western-sydney/` | living room renovations Parramatta | lounge room renovations Parramatta; living room renovation Parramatta | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 43 | `/areas/western-sydney/blacktown/` | Living room renovations Blacktown | Suburb page | `/areas/western-sydney/` | living room renovations Blacktown | lounge room renovations Blacktown; living room renovation Blacktown | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 44 | `/areas/western-sydney/penrith/` | Living room renovations Penrith | Suburb page | `/areas/western-sydney/` | living room renovations Penrith | lounge room renovations Penrith; living room renovation Penrith | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 45 | `/areas/western-sydney/merrylands/` | Living room renovations Merrylands | Suburb page | `/areas/western-sydney/` | living room renovations Merrylands | lounge room renovations Merrylands; living room renovation Merrylands | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 46 | `/areas/south-west-sydney/liverpool/` | Living room renovations Liverpool | Suburb page | `/areas/south-west-sydney/` | living room renovations Liverpool | lounge room renovations Liverpool; living room renovation Liverpool | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 47 | `/areas/south-west-sydney/edmondson-park/` | Living room renovations Edmondson Park | Suburb page | `/areas/south-west-sydney/` | living room renovations Edmondson Park | lounge room renovations Edmondson Park; living room renovation Edmondson Park | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 48 | `/areas/south-west-sydney/campbelltown/` | Living room renovations Campbelltown | Suburb page | `/areas/south-west-sydney/` | living room renovations Campbelltown | lounge room renovations Campbelltown; living room renovation Campbelltown | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 49 | `/areas/south-west-sydney/camden/` | Living room renovations Camden | Suburb page | `/areas/south-west-sydney/` | living room renovations Camden | lounge room renovations Camden; living room renovation Camden | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 50 | `/areas/south-west-sydney/fairfield/` | Living room renovations Fairfield | Suburb page | `/areas/south-west-sydney/` | living room renovations Fairfield | lounge room renovations Fairfield; living room renovation Fairfield | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 51 | `/areas/south-west-sydney/casula/` | Living room renovations Casula | Suburb page | `/areas/south-west-sydney/` | living room renovations Casula | lounge room renovations Casula; living room renovation Casula | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 52 | `/areas/south-west-sydney/prestons/` | Living room renovations Prestons | Suburb page | `/areas/south-west-sydney/` | living room renovations Prestons | lounge room renovations Prestons; living room renovation Prestons | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 53 | `/areas/south-west-sydney/moorebank/` | Living room renovations Moorebank | Suburb page | `/areas/south-west-sydney/` | living room renovations Moorebank | lounge room renovations Moorebank; living room renovation Moorebank | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 54 | `/areas/south-west-sydney/oran-park/` | Living room renovations Oran Park | Suburb page | `/areas/south-west-sydney/` | living room renovations Oran Park | lounge room renovations Oran Park; living room renovation Oran Park | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 55 | `/areas/south-west-sydney/leppington/` | Living room renovations Leppington | Suburb page | `/areas/south-west-sydney/` | living room renovations Leppington | lounge room renovations Leppington; living room renovation Leppington | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 56 | `/areas/south-west-sydney/austral/` | Living room renovations Austral | Suburb page | `/areas/south-west-sydney/` | living room renovations Austral | lounge room renovations Austral; living room renovation Austral | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 57 | `/areas/south-west-sydney/ingleburn/` | Living room renovations Ingleburn | Suburb page | `/areas/south-west-sydney/` | living room renovations Ingleburn | lounge room renovations Ingleburn; living room renovation Ingleburn | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 58 | `/areas/south-west-sydney/narellan/` | Living room renovations Narellan | Suburb page | `/areas/south-west-sydney/` | living room renovations Narellan | lounge room renovations Narellan; living room renovation Narellan | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 2 (client's extra SW suburbs near base) |
| 59 | `/areas/hills-district/castle-hill/` | Living room renovations Castle Hill | Suburb page | `/areas/hills-district/` | living room renovations Castle Hill | lounge room renovations Castle Hill; living room renovation Castle Hill | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 60 | `/areas/sydney-cbd-and-city/sydney-cbd/` | Living room renovations Sydney CBD | Suburb page | `/areas/sydney-cbd-and-city/` | living room renovations Sydney CBD | lounge room renovations Sydney CBD; living room renovation Sydney CBD | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 61 | `/areas/inner-west/marrickville/` | Living room renovations Marrickville | Suburb page | `/areas/inner-west/` | living room renovations Marrickville | lounge room renovations Marrickville; living room renovation Marrickville | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 62 | `/areas/eastern-suburbs/randwick/` | Living room renovations Randwick | Suburb page | `/areas/eastern-suburbs/` | living room renovations Randwick | lounge room renovations Randwick; living room renovation Randwick | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 63 | `/areas/north-shore/chatswood/` | Living room renovations Chatswood | Suburb page | `/areas/north-shore/` | living room renovations Chatswood | lounge room renovations Chatswood; living room renovation Chatswood | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 64 | `/areas/north-shore/hornsby/` | Living room renovations Hornsby | Suburb page | `/areas/north-shore/` | living room renovations Hornsby | lounge room renovations Hornsby; living room renovation Hornsby | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 65 | `/areas/north-shore/ryde/` | Living room renovations Ryde | Suburb page | `/areas/north-shore/` | living room renovations Ryde | lounge room renovations Ryde; living room renovation Ryde | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 66 | `/areas/northern-beaches/manly/` | Living room renovations Manly | Suburb page | `/areas/northern-beaches/` | living room renovations Manly | lounge room renovations Manly; living room renovation Manly | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 67 | `/areas/canterbury-bankstown/bankstown/` | Living room renovations Bankstown | Suburb page | `/areas/canterbury-bankstown/` | living room renovations Bankstown | lounge room renovations Bankstown; living room renovation Bankstown | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 68 | `/areas/st-george-and-sutherland-shire/hurstville/` | Living room renovations Hurstville | Suburb page | `/areas/st-george-and-sutherland-shire/` | living room renovations Hurstville | lounge room renovations Hurstville; living room renovation Hurstville | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 69 | `/areas/st-george-and-sutherland-shire/rockdale/` | Living room renovations Rockdale | Suburb page | `/areas/st-george-and-sutherland-shire/` | living room renovations Rockdale | lounge room renovations Rockdale; living room renovation Rockdale | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 70 | `/areas/st-george-and-sutherland-shire/sutherland/` | Living room renovations Sutherland | Suburb page | `/areas/st-george-and-sutherland-shire/` | living room renovations Sutherland | lounge room renovations Sutherland; living room renovation Sutherland | Own suburb only. Needs real local detail (housing stock, council, strata mix, local jobs) to pass the page-deserving test. | Phase 1 (client's first 21) |
| 71 | `/projects/` | Projects and before-after gallery | Portfolio hub | `/` | living room renovation projects Sydney | living room renovation before and after Sydney; our work | Case studies at /projects/[suburb]-[project-type]/ once Mutee sends project images. Before-after images: assets/images/before-after/. | - |
| 72 | `/guides/` | Guides hub | Guides hub | `/` | living room renovation guides (navigational) | homeowner guides | Hub only. | - |
| 73 | `/guides/living-room-renovation-timeline/` | How long a living room renovation takes | Guide (informational) | `/guides/` | how long does a living room renovation take | living room renovation process; open plan renovation sequence; can I live at home during a renovation | Informational only. Links up to commercial parent /living-room-renovation-cost-sydney/; never targets its money keyword. | Commercial parent: /living-room-renovation-cost-sydney/ |
| 74 | `/guides/cosmetic-vs-full-living-room-renovation/` | Cosmetic refresh vs full renovation | Guide (informational) | `/guides/` | cosmetic vs full living room renovation | living room makeover vs renovation; partial vs complete renovation; what to repair before a cosmetic upgrade | Informational only. Links up to commercial parent /living-room-renovation-cost-sydney/; never targets its money keyword. | Commercial parent: /living-room-renovation-cost-sydney/ |
| 75 | `/guides/how-to-compare-renovation-quotes-sydney/` | How to compare renovation quotes | Guide (informational) | `/guides/` | how to compare renovation quotes Sydney | why living room renovation quotes vary; quote inclusions and exclusions; GST in renovation quotes | Informational only. Links up to commercial parent /living-room-renovation-cost-sydney/; never targets its money keyword. | Commercial parent: /living-room-renovation-cost-sydney/ |
| 76 | `/guides/nsw-renovation-contract-checklist/` | NSW renovation contract checklist | Guide (informational) | `/guides/` | NSW renovation contract checklist | written building contract over $5,000; 10% deposit cap; home building compensation insurance over $20,000; check builder licence NSW | Informational only. Links up to commercial parent /about/; never targets its money keyword. | Commercial parent: /about/ |
| 77 | `/guides/is-my-wall-load-bearing/` | How to tell if a wall is load bearing | Guide (informational) | `/guides/` | how to tell if a wall is load bearing | what is a load bearing internal wall; LVL vs steel beam; temporary propping | Informational only. Links up to commercial parent /services/living-room-wall-removal/; never targets its money keyword. | Commercial parent: /services/living-room-wall-removal/ |
| 78 | `/guides/council-approval-for-renovations-nsw/` | Council approval for renovations in NSW | Guide (informational) | `/guides/` | do I need council approval to renovate NSW | exempt development internal alterations NSW; complying development (CDC) vs DA; heritage conservation area renovation | Informational only. Links up to commercial parent /services/open-plan-living-renovation/; never targets its money keyword. | Commercial parent: /services/open-plan-living-renovation/ |
| 79 | `/guides/strata-renovation-approval-nsw/` | Strata renovation approval in NSW | Guide (informational) | `/guides/` | strata renovation approval NSW | cosmetic vs minor vs major strata renovations; strata hard flooring acoustic certificate; special resolution for structural work | Informational only. Links up to commercial parent /services/apartment-living-room-renovations/; never targets its money keyword. | Commercial parent: /services/apartment-living-room-renovations/ |
| 80 | `/guides/apartment-vs-house-living-room-renovation/` | Renovating an apartment vs a house | Guide (informational) | `/guides/` | apartment vs house living room renovation | access, lift bookings and work hours; noise rules; wall changes in apartments vs houses | Informational only. Links up to commercial parent /services/apartment-living-room-renovations/; never targets its money keyword. | Commercial parent: /services/apartment-living-room-renovations/ |
| 81 | `/guides/best-flooring-for-living-rooms/` | Best flooring for living rooms | Guide (informational) | `/guides/` | best flooring for living room | timber vs hybrid vs carpet vs tiles; flooring for apartments and acoustics; pet-friendly flooring | Informational only. Links up to commercial parent /services/living-room-flooring-installation/; never targets its money keyword. | Commercial parent: /services/living-room-flooring-installation/ |
| 82 | `/guides/living-room-lighting-design-guide/` | Living room lighting design | Guide (informational) | `/guides/` | living room lighting design | layered lighting living room; how many downlights for a living room; lighting after wall removal | Informational only. Links up to commercial parent /services/living-room-lighting-installation/; never targets its money keyword. | Commercial parent: /services/living-room-lighting-installation/ |
| 83 | `/guides/luxury-living-room-materials/` | Luxury living room materials | Guide (informational) | `/guides/` | luxury living room materials | natural stone, timber veneer and premium finishes; upkeep and trade-offs | Informational only. Links up to commercial parent /services/luxury-living-room-renovations/; never targets its money keyword. | Commercial parent: /services/luxury-living-room-renovations/ |
| 84 | `/guides/living-room-renovation-ideas/` | Living room renovation ideas | Guide (informational) | `/guides/` | living room renovation ideas | modern living room ideas Australia; small living room ideas; living room makeover ideas on a budget | Informational only. Links up to commercial parent /; never targets its money keyword. | Commercial parent: / |
| 85 | `/guides/asbestos-in-home-renovations-nsw/` | Asbestos in older Sydney homes | Guide (informational) | `/guides/` | asbestos in home renovations NSW | asbestos in ceiling linings; old vinyl flooring; asbestos check before renovating a pre-1990 home | Informational only. Links up to commercial parent /services/living-room-structural-repairs/; never targets its money keyword. | Commercial parent: /services/living-room-structural-repairs/ |

## 6. Internal link map

Also on every page: logo link to `/`, breadcrumb up to the parent, header nav (Services, Areas, Projects, Cost, Guides, About) and the header CTA button **Discuss My Project** to `/contact/#quote-form`. Every page also has a final CTA block linking to the same form (see section 2 for wording). Footer: Services hub, Areas hub, Contact, Privacy, Terms (no keyword-stuffed footer lists). Anchors below are unique to each target; vary them in body copy.

| URL | Links out to (in-content) | Linked from | Anchors for this page |
|---|---|---|---|
| `/` | `/about/`, `/contact/`, `/services/`, `/areas/`, `/projects/`, `/guides/`, `/living-room-renovation-cost-sydney/`, `/services/open-plan-living-renovation/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-tiling/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/services/living-room-lighting-installation/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-window-replacement/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/`, `/services/living-room-structural-repairs/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-extension/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/luxury-living-room-renovations/`, `/services/small-living-room-renovations/`, `/areas/western-sydney/`, `/areas/south-west-sydney/`, `/areas/hills-district/`, `/areas/sydney-cbd-and-city/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/northern-beaches/`, `/areas/canterbury-bankstown/`, `/areas/st-george-and-sutherland-shire/` | `/about/`, `/areas/`, `/areas/canterbury-bankstown/`, `/areas/canterbury-bankstown/bankstown/`, `/areas/eastern-suburbs/`, `/areas/eastern-suburbs/randwick/`, `/areas/hills-district/`, `/areas/hills-district/castle-hill/`, `/areas/inner-west/`, `/areas/inner-west/marrickville/`, `/areas/north-shore/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/hornsby/`, `/areas/north-shore/ryde/`, `/areas/northern-beaches/`, `/areas/northern-beaches/manly/`, `/areas/south-west-sydney/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/narellan/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/prestons/`, `/areas/st-george-and-sutherland-shire/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/rockdale/`, `/areas/st-george-and-sutherland-shire/sutherland/`, `/areas/sydney-cbd-and-city/`, `/areas/sydney-cbd-and-city/sydney-cbd/`, `/areas/western-sydney/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/`, `/contact/`, `/guides/`, `/guides/apartment-vs-house-living-room-renovation/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-lighting-design-guide/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/luxury-living-room-materials/`, `/guides/nsw-renovation-contract-checklist/`, `/guides/strata-renovation-approval-nsw/`, `/living-room-renovation-cost-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/luxury-living-room-renovations/`, `/services/open-plan-living-renovation/`, `/services/small-living-room-renovations/`, `/terms/` | Living Room Renovations Sydney; home |
| `/about/` | `/`, `/services/`, `/projects/`, `/contact/`, `/guides/nsw-renovation-contract-checklist/` | `/`, `/guides/nsw-renovation-contract-checklist/` | about our team; who we are |
| `/contact/` | `/`, `/services/`, `/areas/`, `/privacy-policy/`, `/terms/` | `/`, `/about/`, `/areas/`, `/areas/canterbury-bankstown/`, `/areas/canterbury-bankstown/bankstown/`, `/areas/eastern-suburbs/`, `/areas/eastern-suburbs/randwick/`, `/areas/hills-district/`, `/areas/hills-district/castle-hill/`, `/areas/inner-west/`, `/areas/inner-west/marrickville/`, `/areas/north-shore/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/hornsby/`, `/areas/north-shore/ryde/`, `/areas/northern-beaches/`, `/areas/northern-beaches/manly/`, `/areas/south-west-sydney/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/narellan/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/prestons/`, `/areas/st-george-and-sutherland-shire/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/rockdale/`, `/areas/st-george-and-sutherland-shire/sutherland/`, `/areas/sydney-cbd-and-city/`, `/areas/sydney-cbd-and-city/sydney-cbd/`, `/areas/western-sydney/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/`, `/guides/apartment-vs-house-living-room-renovation/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-lighting-design-guide/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/luxury-living-room-materials/`, `/guides/nsw-renovation-contract-checklist/`, `/guides/strata-renovation-approval-nsw/`, `/living-room-renovation-cost-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/luxury-living-room-renovations/`, `/services/open-plan-living-renovation/`, `/services/small-living-room-renovations/`, `/terms/` | get a free quote; request a quote; contact us |
| `/privacy-policy/` | `/`, `/contact/` | `/contact/` | privacy policy |
| `/terms/` | `/`, `/contact/` | `/contact/` | website terms |
| `/living-room-renovation-cost-sydney/` | `/`, `/services/`, `/contact/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/guides/living-room-renovation-timeline/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/services/small-living-room-renovations/`, `/services/luxury-living-room-renovations/`, `/services/living-room-wall-removal/`, `/services/open-plan-living-renovation/` | `/`, `/areas/canterbury-bankstown/bankstown/`, `/areas/eastern-suburbs/randwick/`, `/areas/hills-district/castle-hill/`, `/areas/inner-west/marrickville/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/hornsby/`, `/areas/north-shore/ryde/`, `/areas/northern-beaches/manly/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/narellan/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/prestons/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/rockdale/`, `/areas/st-george-and-sutherland-shire/sutherland/`, `/areas/sydney-cbd-and-city/sydney-cbd/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/`, `/guides/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/guides/living-room-renovation-timeline/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/luxury-living-room-renovations/`, `/services/open-plan-living-renovation/`, `/services/small-living-room-renovations/` | renovation costs in Sydney; what a renovation costs; pricing guide |
| `/services/` | `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/areas/`, `/services/open-plan-living-renovation/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-tiling/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/services/living-room-lighting-installation/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-window-replacement/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/`, `/services/living-room-structural-repairs/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-extension/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/luxury-living-room-renovations/`, `/services/small-living-room-renovations/` | `/`, `/about/`, `/areas/`, `/areas/canterbury-bankstown/`, `/areas/canterbury-bankstown/bankstown/`, `/areas/eastern-suburbs/`, `/areas/eastern-suburbs/randwick/`, `/areas/hills-district/`, `/areas/hills-district/castle-hill/`, `/areas/inner-west/`, `/areas/inner-west/marrickville/`, `/areas/north-shore/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/hornsby/`, `/areas/north-shore/ryde/`, `/areas/northern-beaches/`, `/areas/northern-beaches/manly/`, `/areas/south-west-sydney/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/narellan/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/prestons/`, `/areas/st-george-and-sutherland-shire/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/rockdale/`, `/areas/st-george-and-sutherland-shire/sutherland/`, `/areas/sydney-cbd-and-city/`, `/areas/sydney-cbd-and-city/sydney-cbd/`, `/areas/western-sydney/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/`, `/contact/`, `/guides/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/luxury-living-room-renovations/`, `/services/open-plan-living-renovation/`, `/services/small-living-room-renovations/` | all our services; full list of services |
| `/services/open-plan-living-renovation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-wall-removal/`, `/services/living-room-flooring-installation/`, `/services/living-room-lighting-installation/`, `/guides/council-approval-for-renovations-nsw/` | `/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/is-my-wall-load-bearing/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/`, `/services/living-room-wall-removal/` | open-plan living renovations; opening up your living and dining area |
| `/services/living-room-wall-removal/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/open-plan-living-renovation/`, `/services/living-room-structural-repairs/`, `/guides/is-my-wall-load-bearing/` | `/`, `/guides/is-my-wall-load-bearing/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/living-room-structural-repairs/`, `/services/open-plan-living-renovation/` | wall removal; taking out a wall safely |
| `/services/living-room-wall-renovation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-plastering/`, `/services/living-room-painting/` | `/`, `/services/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-plastering/` | wall renovations; relining and rebuilding walls |
| `/services/living-room-feature-wall-installation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-lighting-installation/`, `/services/living-room-wall-renovation/` | `/`, `/guides/living-room-renovation-ideas/`, `/services/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-painting/`, `/services/living-room-wall-renovation/` | feature walls; a statement feature wall |
| `/services/living-room-custom-cabinetry/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/luxury-living-room-renovations/`, `/guides/living-room-renovation-ideas/` | `/`, `/guides/living-room-renovation-ideas/`, `/guides/luxury-living-room-materials/`, `/services/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/luxury-living-room-renovations/`, `/services/small-living-room-renovations/` | custom cabinetry; built-in TV units and joinery |
| `/services/living-room-flooring-installation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-floor-tiling/`, `/services/apartment-living-room-renovations/`, `/guides/best-flooring-for-living-rooms/` | `/`, `/guides/best-flooring-for-living-rooms/`, `/guides/strata-renovation-approval-nsw/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/living-room-floor-tiling/`, `/services/living-room-water-damage-restoration/`, `/services/open-plan-living-renovation/` | flooring installation; new timber or hybrid floors |
| `/services/living-room-floor-tiling/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-flooring-installation/`, `/guides/best-flooring-for-living-rooms/` | `/`, `/guides/best-flooring-for-living-rooms/`, `/services/`, `/services/living-room-flooring-installation/` | floor tiling; tiled living room floors |
| `/services/living-room-ceiling-renovation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-plastering/`, `/services/living-room-lighting-installation/`, `/services/living-room-insulation-installation/` | `/`, `/services/`, `/services/heritage-living-room-restorations/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-plastering/` | ceiling renovations; replacing an old ceiling |
| `/services/living-room-plastering/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-painting/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-wall-renovation/`, `/guides/asbestos-in-home-renovations-nsw/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-painting/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/` | plastering; plaster and cornice repairs |
| `/services/living-room-painting/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-plastering/`, `/services/living-room-feature-wall-installation/`, `/services/small-living-room-renovations/` | `/`, `/services/`, `/services/living-room-plastering/`, `/services/living-room-wall-renovation/`, `/services/small-living-room-renovations/` | living room painting; interior painting |
| `/services/living-room-lighting-installation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-ceiling-renovation/`, `/guides/living-room-lighting-design-guide/` | `/`, `/guides/living-room-lighting-design-guide/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-feature-wall-installation/`, `/services/luxury-living-room-renovations/`, `/services/open-plan-living-renovation/` | lighting installation; new downlights and feature lighting |
| `/services/living-room-electrical-upgrades/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-lighting-installation/`, `/services/living-room-custom-cabinetry/` | `/`, `/guides/living-room-lighting-design-guide/`, `/services/`, `/services/living-room-lighting-installation/` | electrical upgrades; extra power and data points |
| `/services/living-room-fireplace-renovation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-custom-cabinetry/`, `/services/heritage-living-room-restorations/`, `/services/luxury-living-room-renovations/` | `/`, `/services/`, `/services/heritage-living-room-restorations/`, `/services/living-room-custom-cabinetry/`, `/services/luxury-living-room-renovations/` | fireplace renovations; a new feature fireplace |
| `/services/living-room-window-replacement/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/` | `/`, `/services/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/` | window replacement; new double-glazed windows |
| `/services/living-room-door-replacement/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | `/`, `/services/`, `/services/living-room-window-replacement/` | door replacement; new sliding or French doors |
| `/services/living-room-insulation-installation/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-window-replacement/`, `/services/apartment-living-room-renovations/` | `/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-window-replacement/` | insulation installation; better insulation and soundproofing |
| `/services/living-room-structural-repairs/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-wall-removal/`, `/services/living-room-water-damage-restoration/`, `/guides/is-my-wall-load-bearing/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/services/`, `/services/living-room-wall-removal/`, `/services/living-room-water-damage-restoration/` | structural repairs; fixing cracks and sagging floors |
| `/services/living-room-water-damage-restoration/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-structural-repairs/`, `/services/living-room-plastering/`, `/services/living-room-flooring-installation/` | `/`, `/services/`, `/services/living-room-structural-repairs/` | water damage restoration; repairing water-damaged rooms |
| `/services/living-room-extension/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/open-plan-living-renovation/`, `/guides/council-approval-for-renovations-nsw/` | `/`, `/guides/council-approval-for-renovations-nsw/`, `/services/` | living room extensions; adding a family room |
| `/services/apartment-living-room-renovations/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-flooring-installation/`, `/services/small-living-room-renovations/`, `/guides/strata-renovation-approval-nsw/`, `/guides/apartment-vs-house-living-room-renovation/` | `/`, `/guides/apartment-vs-house-living-room-renovation/`, `/guides/strata-renovation-approval-nsw/`, `/services/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/small-living-room-renovations/` | apartment and strata renovations; renovating a unit living room |
| `/services/heritage-living-room-restorations/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-ceiling-renovation/`, `/guides/council-approval-for-renovations-nsw/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/council-approval-for-renovations-nsw/`, `/services/`, `/services/living-room-fireplace-renovation/` | heritage and period restorations; restoring a federation or terrace living room |
| `/services/luxury-living-room-renovations/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-lighting-installation/`, `/guides/luxury-living-room-materials/` | `/`, `/guides/luxury-living-room-materials/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-fireplace-renovation/` | luxury renovations; high-end living room projects |
| `/services/small-living-room-renovations/` | `/services/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/living-room-painting/`, `/services/living-room-custom-cabinetry/`, `/services/apartment-living-room-renovations/`, `/guides/living-room-renovation-ideas/`, `/guides/cosmetic-vs-full-living-room-renovation/` | `/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/living-room-renovation-ideas/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/living-room-painting/` | small living room renovations; making a small lounge work harder |
| `/areas/` | `/`, `/contact/`, `/services/`, `/areas/western-sydney/`, `/areas/south-west-sydney/`, `/areas/hills-district/`, `/areas/sydney-cbd-and-city/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/northern-beaches/`, `/areas/canterbury-bankstown/`, `/areas/st-george-and-sutherland-shire/` | `/`, `/areas/canterbury-bankstown/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/northern-beaches/`, `/areas/south-west-sydney/`, `/areas/st-george-and-sutherland-shire/`, `/areas/sydney-cbd-and-city/`, `/areas/western-sydney/`, `/contact/`, `/projects/`, `/services/` | areas we service; see every area we cover |
| `/areas/western-sydney/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/penrith/`, `/areas/western-sydney/merrylands/`, `/areas/hills-district/`, `/areas/south-west-sydney/` | `/`, `/areas/`, `/areas/hills-district/`, `/areas/south-west-sydney/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/` | Western Sydney renovations; our Western Sydney service area |
| `/areas/south-west-sydney/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/prestons/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/narellan/`, `/areas/western-sydney/`, `/areas/canterbury-bankstown/` | `/`, `/areas/`, `/areas/canterbury-bankstown/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/narellan/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/prestons/`, `/areas/western-sydney/` | South West Sydney renovations; our South West Sydney service area |
| `/areas/hills-district/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/hills-district/castle-hill/`, `/areas/western-sydney/`, `/areas/north-shore/` | `/`, `/areas/`, `/areas/hills-district/castle-hill/`, `/areas/north-shore/`, `/areas/western-sydney/` | Hills District renovations; our Hills District service area |
| `/areas/sydney-cbd-and-city/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/sydney-cbd-and-city/sydney-cbd/`, `/areas/inner-west/`, `/areas/eastern-suburbs/` | `/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/inner-west/`, `/areas/sydney-cbd-and-city/sydney-cbd/` | Sydney CBD and City renovations; our Sydney CBD and City service area |
| `/areas/inner-west/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/inner-west/marrickville/`, `/areas/sydney-cbd-and-city/`, `/areas/canterbury-bankstown/` | `/`, `/areas/`, `/areas/inner-west/marrickville/`, `/areas/sydney-cbd-and-city/` | Inner West renovations; our Inner West service area |
| `/areas/eastern-suburbs/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/eastern-suburbs/randwick/`, `/areas/sydney-cbd-and-city/`, `/areas/st-george-and-sutherland-shire/` | `/`, `/areas/`, `/areas/eastern-suburbs/randwick/`, `/areas/northern-beaches/`, `/areas/st-george-and-sutherland-shire/`, `/areas/sydney-cbd-and-city/` | Eastern Suburbs renovations; our Eastern Suburbs service area |
| `/areas/north-shore/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/hornsby/`, `/areas/north-shore/ryde/`, `/areas/northern-beaches/`, `/areas/hills-district/` | `/`, `/areas/`, `/areas/hills-district/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/hornsby/`, `/areas/north-shore/ryde/`, `/areas/northern-beaches/` | North Shore renovations; our North Shore service area |
| `/areas/northern-beaches/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/northern-beaches/manly/`, `/areas/north-shore/`, `/areas/eastern-suburbs/` | `/`, `/areas/`, `/areas/north-shore/`, `/areas/northern-beaches/manly/` | Northern Beaches renovations; our Northern Beaches service area |
| `/areas/canterbury-bankstown/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/canterbury-bankstown/bankstown/`, `/areas/south-west-sydney/`, `/areas/st-george-and-sutherland-shire/` | `/`, `/areas/`, `/areas/canterbury-bankstown/bankstown/`, `/areas/inner-west/`, `/areas/south-west-sydney/`, `/areas/st-george-and-sutherland-shire/` | Canterbury-Bankstown renovations; our Canterbury-Bankstown service area |
| `/areas/st-george-and-sutherland-shire/` | `/areas/`, `/`, `/contact/`, `/services/`, `/projects/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/rockdale/`, `/areas/st-george-and-sutherland-shire/sutherland/`, `/areas/canterbury-bankstown/`, `/areas/eastern-suburbs/` | `/`, `/areas/`, `/areas/canterbury-bankstown/`, `/areas/eastern-suburbs/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/rockdale/`, `/areas/st-george-and-sutherland-shire/sutherland/` | St George and Sutherland Shire renovations; our St George and Sutherland Shire service area |
| `/areas/western-sydney/parramatta/` | `/areas/western-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/western-sydney/blacktown/` | `/areas/western-sydney/`, `/areas/western-sydney/blacktown/` | Parramatta living room renovations; renovating in Parramatta |
| `/areas/western-sydney/blacktown/` | `/areas/western-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/` | `/areas/western-sydney/`, `/areas/western-sydney/parramatta/`, `/areas/western-sydney/penrith/` | Blacktown living room renovations; renovating in Blacktown |
| `/areas/western-sydney/penrith/` | `/areas/western-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/` | `/areas/western-sydney/`, `/areas/western-sydney/blacktown/`, `/areas/western-sydney/merrylands/` | Penrith living room renovations; renovating in Penrith |
| `/areas/western-sydney/merrylands/` | `/areas/western-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/western-sydney/penrith/` | `/areas/western-sydney/`, `/areas/western-sydney/penrith/` | Merrylands living room renovations; renovating in Merrylands |
| `/areas/south-west-sydney/liverpool/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/edmondson-park/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/edmondson-park/` | Liverpool living room renovations; renovating in Liverpool |
| `/areas/south-west-sydney/edmondson-park/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/liverpool/`, `/areas/south-west-sydney/campbelltown/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/liverpool/` | Edmondson Park living room renovations; renovating in Edmondson Park |
| `/areas/south-west-sydney/campbelltown/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/edmondson-park/`, `/areas/south-west-sydney/camden/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/edmondson-park/` | Campbelltown living room renovations; renovating in Campbelltown |
| `/areas/south-west-sydney/camden/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/fairfield/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/campbelltown/`, `/areas/south-west-sydney/fairfield/` | Camden living room renovations; renovating in Camden |
| `/areas/south-west-sydney/fairfield/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/casula/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/camden/`, `/areas/south-west-sydney/casula/` | Fairfield living room renovations; renovating in Fairfield |
| `/areas/south-west-sydney/casula/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/prestons/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/fairfield/`, `/areas/south-west-sydney/prestons/` | Casula living room renovations; renovating in Casula |
| `/areas/south-west-sydney/prestons/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/moorebank/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/casula/`, `/areas/south-west-sydney/moorebank/` | Prestons living room renovations; renovating in Prestons |
| `/areas/south-west-sydney/moorebank/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/prestons/`, `/areas/south-west-sydney/oran-park/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/prestons/` | Moorebank living room renovations; renovating in Moorebank |
| `/areas/south-west-sydney/oran-park/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/moorebank/`, `/areas/south-west-sydney/leppington/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/moorebank/` | Oran Park living room renovations; renovating in Oran Park |
| `/areas/south-west-sydney/leppington/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/oran-park/`, `/areas/south-west-sydney/austral/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/oran-park/` | Leppington living room renovations; renovating in Leppington |
| `/areas/south-west-sydney/austral/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/leppington/`, `/areas/south-west-sydney/ingleburn/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/ingleburn/`, `/areas/south-west-sydney/leppington/` | Austral living room renovations; renovating in Austral |
| `/areas/south-west-sydney/ingleburn/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/narellan/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/austral/`, `/areas/south-west-sydney/narellan/` | Ingleburn living room renovations; renovating in Ingleburn |
| `/areas/south-west-sydney/narellan/` | `/areas/south-west-sydney/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/south-west-sydney/ingleburn/` | `/areas/south-west-sydney/`, `/areas/south-west-sydney/ingleburn/` | Narellan living room renovations; renovating in Narellan |
| `/areas/hills-district/castle-hill/` | `/areas/hills-district/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/` | `/areas/hills-district/` | Castle Hill living room renovations; renovating in Castle Hill |
| `/areas/sydney-cbd-and-city/sydney-cbd/` | `/areas/sydney-cbd-and-city/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/` | `/areas/sydney-cbd-and-city/` | Sydney CBD living room renovations; renovating in Sydney CBD |
| `/areas/inner-west/marrickville/` | `/areas/inner-west/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/` | `/areas/inner-west/` | Marrickville living room renovations; renovating in Marrickville |
| `/areas/eastern-suburbs/randwick/` | `/areas/eastern-suburbs/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/` | `/areas/eastern-suburbs/` | Randwick living room renovations; renovating in Randwick |
| `/areas/north-shore/chatswood/` | `/areas/north-shore/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/north-shore/hornsby/` | `/areas/north-shore/`, `/areas/north-shore/hornsby/` | Chatswood living room renovations; renovating in Chatswood |
| `/areas/north-shore/hornsby/` | `/areas/north-shore/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/ryde/` | `/areas/north-shore/`, `/areas/north-shore/chatswood/`, `/areas/north-shore/ryde/` | Hornsby living room renovations; renovating in Hornsby |
| `/areas/north-shore/ryde/` | `/areas/north-shore/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/north-shore/hornsby/` | `/areas/north-shore/`, `/areas/north-shore/hornsby/` | Ryde living room renovations; renovating in Ryde |
| `/areas/northern-beaches/manly/` | `/areas/northern-beaches/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/` | `/areas/northern-beaches/` | Manly living room renovations; renovating in Manly |
| `/areas/canterbury-bankstown/bankstown/` | `/areas/canterbury-bankstown/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/` | `/areas/canterbury-bankstown/` | Bankstown living room renovations; renovating in Bankstown |
| `/areas/st-george-and-sutherland-shire/hurstville/` | `/areas/st-george-and-sutherland-shire/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/st-george-and-sutherland-shire/rockdale/` | `/areas/st-george-and-sutherland-shire/`, `/areas/st-george-and-sutherland-shire/rockdale/` | Hurstville living room renovations; renovating in Hurstville |
| `/areas/st-george-and-sutherland-shire/rockdale/` | `/areas/st-george-and-sutherland-shire/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/sutherland/` | `/areas/st-george-and-sutherland-shire/`, `/areas/st-george-and-sutherland-shire/hurstville/`, `/areas/st-george-and-sutherland-shire/sutherland/` | Rockdale living room renovations; renovating in Rockdale |
| `/areas/st-george-and-sutherland-shire/sutherland/` | `/areas/st-george-and-sutherland-shire/`, `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/areas/st-george-and-sutherland-shire/rockdale/` | `/areas/st-george-and-sutherland-shire/`, `/areas/st-george-and-sutherland-shire/rockdale/` | Sutherland living room renovations; renovating in Sutherland |
| `/projects/` | `/`, `/services/`, `/areas/`, `/contact/` | `/`, `/about/`, `/areas/canterbury-bankstown/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/northern-beaches/`, `/areas/south-west-sydney/`, `/areas/st-george-and-sutherland-shire/`, `/areas/sydney-cbd-and-city/`, `/areas/western-sydney/`, `/guides/living-room-renovation-ideas/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/luxury-living-room-renovations/`, `/services/open-plan-living-renovation/`, `/services/small-living-room-renovations/` | recent projects; before-and-after photos |
| `/guides/` | `/`, `/services/`, `/living-room-renovation-cost-sydney/`, `/guides/living-room-renovation-timeline/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/guides/nsw-renovation-contract-checklist/`, `/guides/is-my-wall-load-bearing/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/strata-renovation-approval-nsw/`, `/guides/apartment-vs-house-living-room-renovation/`, `/guides/best-flooring-for-living-rooms/`, `/guides/living-room-lighting-design-guide/`, `/guides/luxury-living-room-materials/`, `/guides/living-room-renovation-ideas/`, `/guides/asbestos-in-home-renovations-nsw/` | `/`, `/guides/apartment-vs-house-living-room-renovation/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-lighting-design-guide/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/luxury-living-room-materials/`, `/guides/nsw-renovation-contract-checklist/`, `/guides/strata-renovation-approval-nsw/` | renovation guides; homeowner guides |
| `/guides/living-room-renovation-timeline/` | `/guides/`, `/`, `/living-room-renovation-cost-sydney/`, `/guides/cosmetic-vs-full-living-room-renovation/`, `/contact/` | `/guides/`, `/living-room-renovation-cost-sydney/` | typical renovation timeline |
| `/guides/cosmetic-vs-full-living-room-renovation/` | `/guides/`, `/`, `/living-room-renovation-cost-sydney/`, `/services/small-living-room-renovations/`, `/services/open-plan-living-renovation/`, `/contact/` | `/guides/`, `/guides/living-room-renovation-timeline/`, `/living-room-renovation-cost-sydney/`, `/services/small-living-room-renovations/` | refresh or full renovation |
| `/guides/how-to-compare-renovation-quotes-sydney/` | `/guides/`, `/`, `/living-room-renovation-cost-sydney/`, `/guides/nsw-renovation-contract-checklist/`, `/contact/` | `/guides/`, `/guides/nsw-renovation-contract-checklist/`, `/living-room-renovation-cost-sydney/` | comparing quotes properly |
| `/guides/nsw-renovation-contract-checklist/` | `/guides/`, `/`, `/about/`, `/guides/how-to-compare-renovation-quotes-sydney/`, `/contact/` | `/about/`, `/guides/`, `/guides/how-to-compare-renovation-quotes-sydney/` | renovation contract checklist |
| `/guides/is-my-wall-load-bearing/` | `/guides/`, `/`, `/services/living-room-wall-removal/`, `/services/open-plan-living-renovation/`, `/guides/council-approval-for-renovations-nsw/`, `/contact/` | `/guides/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/` | checking a load-bearing wall |
| `/guides/council-approval-for-renovations-nsw/` | `/guides/`, `/`, `/services/open-plan-living-renovation/`, `/services/living-room-extension/`, `/services/heritage-living-room-restorations/`, `/contact/` | `/guides/`, `/guides/is-my-wall-load-bearing/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extension/`, `/services/open-plan-living-renovation/` | when council approval is needed |
| `/guides/strata-renovation-approval-nsw/` | `/guides/`, `/`, `/services/apartment-living-room-renovations/`, `/services/living-room-flooring-installation/`, `/guides/apartment-vs-house-living-room-renovation/`, `/contact/` | `/guides/`, `/guides/apartment-vs-house-living-room-renovation/`, `/guides/best-flooring-for-living-rooms/`, `/services/apartment-living-room-renovations/` | getting strata approval |
| `/guides/apartment-vs-house-living-room-renovation/` | `/guides/`, `/`, `/services/apartment-living-room-renovations/`, `/guides/strata-renovation-approval-nsw/`, `/contact/` | `/guides/`, `/guides/strata-renovation-approval-nsw/`, `/services/apartment-living-room-renovations/` | apartment vs house differences |
| `/guides/best-flooring-for-living-rooms/` | `/guides/`, `/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-tiling/`, `/guides/strata-renovation-approval-nsw/`, `/contact/` | `/guides/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/` | comparing flooring types |
| `/guides/living-room-lighting-design-guide/` | `/guides/`, `/`, `/services/living-room-lighting-installation/`, `/services/living-room-electrical-upgrades/`, `/contact/` | `/guides/`, `/services/living-room-lighting-installation/` | planning layered lighting |
| `/guides/luxury-living-room-materials/` | `/guides/`, `/`, `/services/luxury-living-room-renovations/`, `/services/living-room-custom-cabinetry/`, `/contact/` | `/guides/`, `/services/luxury-living-room-renovations/` | choosing premium materials |
| `/guides/living-room-renovation-ideas/` | `/guides/`, `/`, `/services/small-living-room-renovations/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-feature-wall-installation/`, `/projects/`, `/contact/` | `/guides/`, `/services/living-room-custom-cabinetry/`, `/services/small-living-room-renovations/` | design ideas for your lounge |
| `/guides/asbestos-in-home-renovations-nsw/` | `/guides/`, `/`, `/services/living-room-structural-repairs/`, `/services/living-room-plastering/`, `/services/heritage-living-room-restorations/`, `/contact/` | `/guides/`, `/services/living-room-plastering/` | asbestos risks in older homes |

## 7. Publishing order

Batch 1 (with the homepage): items 1-6. Then one page a day in this order. On each publish day add the page's links in and out (section 6) and update `sitemap.xml`.

1. `/about/` (About us)
2. `/contact/` (Contact and free quote (the one quote form))
3. `/services/` (Services hub)
4. `/areas/` (Service areas hub)
5. `/projects/` (Projects and before-after gallery)
6. `/living-room-renovation-cost-sydney/` (Living room renovation cost Sydney)
7. `/services/open-plan-living-renovation/` (Open-plan living renovation)
8. `/services/living-room-wall-removal/` (Wall removal)
9. `/services/living-room-wall-renovation/` (Wall renovation)
10. `/services/living-room-feature-wall-installation/` (Feature wall installation)
11. `/services/living-room-custom-cabinetry/` (Custom cabinetry and TV units)
12. `/services/living-room-flooring-installation/` (Flooring installation)
13. `/services/living-room-floor-tiling/` (Floor tiling)
14. `/services/living-room-ceiling-renovation/` (Ceiling renovation)
15. `/areas/south-west-sydney/` (Living room renovations South West Sydney)
16. `/areas/western-sydney/` (Living room renovations Western Sydney)
17. `/services/living-room-plastering/` (Plastering)
18. `/services/living-room-painting/` (Painting)
19. `/services/living-room-lighting-installation/` (Lighting installation)
20. `/services/living-room-electrical-upgrades/` (Electrical upgrades)
21. `/services/living-room-fireplace-renovation/` (Fireplace renovation)
22. `/services/living-room-window-replacement/` (Window replacement)
23. `/services/living-room-door-replacement/` (Door replacement)
24. `/services/living-room-insulation-installation/` (Insulation installation)
25. `/areas/hills-district/` (Living room renovations Hills District)
26. `/areas/sydney-cbd-and-city/` (Living room renovations Sydney CBD and City)
27. `/areas/inner-west/` (Living room renovations Inner West)
28. `/areas/eastern-suburbs/` (Living room renovations Eastern Suburbs)
29. `/areas/north-shore/` (Living room renovations North Shore)
30. `/areas/northern-beaches/` (Living room renovations Northern Beaches)
31. `/areas/canterbury-bankstown/` (Living room renovations Canterbury-Bankstown)
32. `/areas/st-george-and-sutherland-shire/` (Living room renovations St George and Sutherland Shire)
33. `/services/living-room-structural-repairs/` (Structural repairs)
34. `/services/living-room-water-damage-restoration/` (Water damage restoration)
35. `/services/living-room-extension/` (Living room extension)
36. `/services/apartment-living-room-renovations/` (Apartment and strata living room renovations)
37. `/services/heritage-living-room-restorations/` (Heritage and period living room restorations)
38. `/services/luxury-living-room-renovations/` (Luxury living room renovations)
39. `/services/small-living-room-renovations/` (Small living room renovations)
40. `/areas/western-sydney/parramatta/` (Living room renovations Parramatta)
41. `/areas/western-sydney/blacktown/` (Living room renovations Blacktown)
42. `/areas/western-sydney/penrith/` (Living room renovations Penrith)
43. `/areas/western-sydney/merrylands/` (Living room renovations Merrylands)
44. `/areas/south-west-sydney/liverpool/` (Living room renovations Liverpool)
45. `/areas/south-west-sydney/edmondson-park/` (Living room renovations Edmondson Park)
46. `/areas/south-west-sydney/campbelltown/` (Living room renovations Campbelltown)
47. `/areas/south-west-sydney/camden/` (Living room renovations Camden)
48. `/areas/south-west-sydney/fairfield/` (Living room renovations Fairfield)
49. `/areas/hills-district/castle-hill/` (Living room renovations Castle Hill)
50. `/areas/sydney-cbd-and-city/sydney-cbd/` (Living room renovations Sydney CBD)
51. `/areas/inner-west/marrickville/` (Living room renovations Marrickville)
52. `/areas/eastern-suburbs/randwick/` (Living room renovations Randwick)
53. `/areas/north-shore/chatswood/` (Living room renovations Chatswood)
54. `/areas/north-shore/hornsby/` (Living room renovations Hornsby)
55. `/areas/north-shore/ryde/` (Living room renovations Ryde)
56. `/areas/northern-beaches/manly/` (Living room renovations Manly)
57. `/areas/canterbury-bankstown/bankstown/` (Living room renovations Bankstown)
58. `/areas/st-george-and-sutherland-shire/hurstville/` (Living room renovations Hurstville)
59. `/areas/st-george-and-sutherland-shire/rockdale/` (Living room renovations Rockdale)
60. `/areas/st-george-and-sutherland-shire/sutherland/` (Living room renovations Sutherland)
61. `/guides/` (Guides hub)
62. `/guides/living-room-renovation-timeline/` (How long a living room renovation takes)
63. `/guides/cosmetic-vs-full-living-room-renovation/` (Cosmetic refresh vs full renovation)
64. `/guides/how-to-compare-renovation-quotes-sydney/` (How to compare renovation quotes)
65. `/guides/nsw-renovation-contract-checklist/` (NSW renovation contract checklist)
66. `/guides/is-my-wall-load-bearing/` (How to tell if a wall is load bearing)
67. `/guides/council-approval-for-renovations-nsw/` (Council approval for renovations in NSW)
68. `/guides/strata-renovation-approval-nsw/` (Strata renovation approval in NSW)
69. `/guides/apartment-vs-house-living-room-renovation/` (Renovating an apartment vs a house)
70. `/guides/best-flooring-for-living-rooms/` (Best flooring for living rooms)
71. `/guides/living-room-lighting-design-guide/` (Living room lighting design)
72. `/guides/luxury-living-room-materials/` (Luxury living room materials)
73. `/guides/living-room-renovation-ideas/` (Living room renovation ideas)
74. `/guides/asbestos-in-home-renovations-nsw/` (Asbestos in older Sydney homes)
75. `/areas/south-west-sydney/casula/` (Living room renovations Casula)
76. `/areas/south-west-sydney/prestons/` (Living room renovations Prestons)
77. `/areas/south-west-sydney/moorebank/` (Living room renovations Moorebank)
78. `/areas/south-west-sydney/oran-park/` (Living room renovations Oran Park)
79. `/areas/south-west-sydney/leppington/` (Living room renovations Leppington)
80. `/areas/south-west-sydney/austral/` (Living room renovations Austral)
81. `/areas/south-west-sydney/ingleburn/` (Living room renovations Ingleburn)
82. `/areas/south-west-sydney/narellan/` (Living room renovations Narellan)
83. `/privacy-policy/` (Privacy policy)
84. `/terms/` (Website terms)
