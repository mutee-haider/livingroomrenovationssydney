# Site structure and internal link plan: Living Room Renovations Sydney

Built with the seo-content-writing-skill, Section 20 (new-site build) and Section 11 (architecture). Every page is a folder with a blank `index.html`, so each serves at a clean URL (`/services/living-room-flooring/` and so on).

**Status:** structure only. All page files are blank. Keyword clusters are planned from the business scope and are **UNVERIFIED**: no AU search-volume tool data or live Google AU SERP was available here. Confirm each one with SERP research before writing that page.

## 1. Folder tree

```
livingroomrenovationssydney/
├── about/
│   └── index.html
├── areas/
│   ├── eastern-suburbs/
│   │   └── index.html
│   ├── hills-district/
│   │   └── index.html
│   ├── inner-west/
│   │   └── index.html
│   ├── north-shore/
│   │   └── index.html
│   ├── north-sydney/
│   │   └── index.html
│   ├── northern-beaches/
│   │   └── index.html
│   ├── parramatta/
│   │   └── index.html
│   ├── sutherland-shire/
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
│   ├── skills/   (SEO skill files)
│   └── SITE-STRUCTURE.md
├── guides/
│   ├── asbestos-in-home-renovations-nsw/
│   │   └── index.html
│   ├── best-flooring-for-living-rooms/
│   │   └── index.html
│   ├── council-approval-for-renovations-nsw/
│   │   └── index.html
│   ├── how-to-choose-a-renovation-builder-nsw/
│   │   └── index.html
│   ├── is-my-wall-load-bearing/
│   │   └── index.html
│   ├── living-room-renovation-ideas/
│   │   └── index.html
│   ├── living-room-renovation-timeline/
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

## 2. Keyword ownership rules (no cannibalization)

- **Homepage owns "living room renovations Sydney"** and its close variants. No other page uses it in its title, H1 or as a link anchor pointing elsewhere.
- **Services hub** (`/services/`) owns "living room renovation services" (what is included, types of work). It is a short list page, not a second homepage.
- **Areas hub** (`/areas/`) is navigational only (map + region list). Sydney-level money terms stay on the homepage.
- **Each sub-service** owns only its own service term (for example "built in TV unit Sydney"). Informational versions of the same topic ("best flooring for living room", "is my wall load bearing") belong to the matching guide, which links up to the service.
- **Each area page** owns "living room renovations [region]" and only that region's suburbs. North Sydney = Lower North Shore (North Sydney LGA); North Shore = Upper North Shore (Ku-ring-gai, Hornsby, Chatswood). They never share suburbs.
- **Cost page** owns all "cost / price / budget" queries. When it goes live, the homepage cost section becomes a short summary with a link to it.
- **Service + area pages** (for example "/areas/inner-west/heritage-restorations/") are **not created**: they fail the page-deserving test until demand data and real local projects exist. Add them later only with evidence.
- **Images** (supplied by Mutee): `assets/images/services/[service-slug]/` (4 per service, folder names match the service page slugs), `assets/images/before-after/` (10 comparisons), `assets/images/home/` and `assets/images/brand/` (logo). The 'living-room-renovation' image set went to `home/` instead of a service page, because a /services/living-room-renovation/ page would compete with the homepage for its main keyword.
- **Overlapping services, split on purpose:** wall removal (taking a wall out) vs open-plan living renovation (whole redesign); flooring installation (timber, hybrid, laminate) vs floor tiling; ceiling renovation (full replacement) vs plastering (repairs) vs wall renovation (relining) vs feature walls (decorative); lighting installation (fittings) vs electrical upgrades (power, data, switchboard); structural repairs vs water damage restoration. Each page must stay on its side of that line.
- **Case studies** go at `/projects/[suburb]-[project-type]/` only for real jobs with real photos.
- Folders marked `[BUSINESS TO CONFIRM]` in the register (services offered, areas served) should be deleted if the business doesn't actually do that work or cover that area.

## 3. Page register (URL, parent, owned cluster)

| # | URL | Page | Type | Section | Parent | Owns (primary) | Secondary / tertiary | Keep off this page | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `/` | Homepage | Homepage (brand + main service + Sydney) | Core | `-` | living room renovations Sydney | living room renovation Sydney; Sydney living room renovations; living room renovators Sydney; living room builders Sydney | Do not target any single suburb/region, any single sub-service, or 'cost' as a main topic (cost page owns it). | - |
| 2 | `/about/` | About us | About / trust | Core | `/` | about Living Room Renovations Sydney (brand) | licensed renovation builder Sydney [verify]; who we are | No service or suburb keyword targeting. | - |
| 3 | `/contact/` | Contact and free quote | Contact / conversion | Core | `/` | contact Living Room Renovations Sydney (brand) | free living room renovation quote; book a home consultation | No service keyword targeting beyond 'quote'. | - |
| 4 | `/privacy-policy/` | Privacy policy | Legal | Utility | `/` | none (brand utility page) | - | Noindex not needed; keep out of main nav, link from footer. | - |
| 5 | `/terms/` | Website terms | Legal | Utility | `/` | none (legal utility page) | - | Footer link only. | - |
| 6 | `/services/` | Services hub | Service hub (lists every service) | Core | `/` | living room renovation services | what's included in a living room renovation; types of living room renovation | Never 'living room renovations Sydney' as the title/H1 focus (homepage owns it). Keep short: one summary + link per service. | - |
| 7 | `/services/open-plan-living-renovation/` | Open-plan living renovation | Service (sub-service) | Core | `/services/` | open plan living renovation Sydney | open plan conversion; combine kitchen and living room; open plan layout redesign | Homepage owns 'living room renovations Sydney'. The structural act of taking a wall out belongs to /services/living-room-wall-removal/; this page owns the whole open-plan redesign. | Images: assets/images/services/open-plan-living-renovation/ (4 supplied) |
| 8 | `/services/living-room-wall-removal/` | Living room wall removal | Service (sub-service) | Core | `/services/` | wall removal Sydney | load bearing wall removal Sydney; remove wall between kitchen and living room; non-structural wall removal | Homepage owns 'living room renovations Sydney'. 'How to tell if a wall is load bearing' belongs to the guide; full open-plan redesign belongs to the open-plan page. | Images: assets/images/services/living-room-wall-removal/ (4 supplied) |
| 9 | `/services/living-room-wall-renovation/` | Living room wall renovation | Service (sub-service) | Core | `/services/` | living room wall renovation Sydney | wall relining; replace old walls; wall resurfacing | Homepage owns 'living room renovations Sydney'. Decorative panelling = feature wall page; patch repairs = plastering page. | Images: assets/images/services/living-room-wall-renovation/ (4 supplied) |
| 10 | `/services/living-room-feature-wall-installation/` | Feature wall installation | Service (sub-service) | Core | `/services/` | feature wall installation Sydney | VJ panelling; timber slat wall; stone feature wall; TV feature wall | Homepage owns 'living room renovations Sydney'. Built-in cabinetry/TV units belong to the custom cabinetry page. | Images: assets/images/services/living-room-feature-wall-installation/ (4 supplied) |
| 11 | `/services/living-room-custom-cabinetry/` | Custom cabinetry and TV units | Service (sub-service) | Core | `/services/` | custom cabinetry Sydney | built in TV unit Sydney; living room joinery; built-in shelving; media wall cabinetry | Homepage owns 'living room renovations Sydney'. Not 'living room ideas' (ideas guide). | Images: assets/images/services/living-room-custom-cabinetry/ (4 supplied) |
| 12 | `/services/living-room-flooring-installation/` | Flooring installation | Service (sub-service) | Core | `/services/` | flooring installation Sydney | timber flooring installation; hybrid / engineered / laminate flooring installers Sydney; floor sanding and polishing | Homepage owns 'living room renovations Sydney'. Tiles belong to the floor tiling page; 'best flooring for living room' comparison belongs to the guide. | Images: assets/images/services/living-room-flooring-installation/ (4 supplied) |
| 13 | `/services/living-room-floor-tiling/` | Floor tiling | Service (sub-service) | Core | `/services/` | floor tiling Sydney | living room floor tiles; porcelain floor tiling; tile installation | Homepage owns 'living room renovations Sydney'. Timber/hybrid/laminate belong to the flooring installation page. | Images: assets/images/services/living-room-floor-tiling/ (4 supplied) |
| 14 | `/services/living-room-ceiling-renovation/` | Ceiling renovation | Service (sub-service) | Core | `/services/` | ceiling renovation Sydney | ceiling replacement; raked / coffered ceiling; bulkheads; cornice installation | Homepage owns 'living room renovations Sydney'. Small patch repairs belong to the plastering page. | Images: assets/images/services/living-room-ceiling-renovation/ (4 supplied) |
| 15 | `/services/living-room-plastering/` | Plastering | Service (sub-service) | Core | `/services/` | plastering Sydney living room | plaster repairs; cornice repair; skim coating; patching cracks | Homepage owns 'living room renovations Sydney'. Full ceiling replacement = ceiling page; full wall relining = wall renovation page. | Images: assets/images/services/living-room-plastering/ (4 supplied) |
| 16 | `/services/living-room-painting/` | Painting | Service (sub-service) | Core | `/services/` | living room painting Sydney | interior painting living room; ceiling painting; colour consultation | Homepage owns 'living room renovations Sydney'. Do not target generic 'painters Sydney' (different business type). | Images: assets/images/services/living-room-painting/ (4 supplied) |
| 17 | `/services/living-room-lighting-installation/` | Lighting installation | Service (sub-service) | Core | `/services/` | living room lighting installation Sydney | downlights installation; pendant and feature lighting; LED strip lighting; dimmers | Homepage owns 'living room renovations Sydney'. Power points, switchboards and data belong to the electrical page; lighting 'ideas' stay in the ideas guide. | Images: assets/images/services/living-room-lighting-installation/ (4 supplied) |
| 18 | `/services/living-room-electrical-upgrades/` | Electrical upgrades | Service (sub-service) | Core | `/services/` | living room electrical upgrades Sydney | power points installation; switchboard upgrade; data and TV points; rewiring | Homepage owns 'living room renovations Sydney'. Light fittings belong to the lighting installation page. | Images: assets/images/services/living-room-electrical-upgrades/ (4 supplied) |
| 19 | `/services/living-room-fireplace-renovation/` | Fireplace renovation | Service (sub-service) | Core | `/services/` | fireplace renovation Sydney | fireplace makeover; gas fireplace installation Sydney; fireplace removal | Homepage owns 'living room renovations Sydney'. - | Images: assets/images/services/living-room-fireplace-renovation/ (4 supplied) |
| 20 | `/services/living-room-window-replacement/` | Window replacement | Service (sub-service) | Core | `/services/` | window replacement Sydney | double glazed windows Sydney; aluminium / timber window replacement; bay windows | Homepage owns 'living room renovations Sydney'. Doors belong to the door replacement page. | Images: assets/images/services/living-room-window-replacement/ (4 supplied) |
| 21 | `/services/living-room-door-replacement/` | Door replacement | Service (sub-service) | Core | `/services/` | door replacement Sydney | sliding door replacement; french doors; bi-fold doors; internal door replacement | Homepage owns 'living room renovations Sydney'. Windows belong to the window replacement page. | Images: assets/images/services/living-room-door-replacement/ (4 supplied) |
| 22 | `/services/living-room-insulation-installation/` | Insulation installation | Service (sub-service) | Core | `/services/` | insulation installation Sydney | wall insulation; ceiling insulation batts; acoustic insulation living room | Homepage owns 'living room renovations Sydney'. - | Images: assets/images/services/living-room-insulation-installation/ (4 supplied) |
| 23 | `/services/living-room-structural-repairs/` | Structural repairs | Service (sub-service) | Core | `/services/` | structural repairs Sydney | cracked walls repair; sagging floor repair; subfloor and bearer repairs; beam replacement | Homepage owns 'living room renovations Sydney'. Planned wall removal belongs to the wall removal page. | Images: assets/images/services/living-room-structural-repairs/ (4 supplied) |
| 24 | `/services/living-room-water-damage-restoration/` | Water damage restoration | Service (sub-service) | Core | `/services/` | water damage restoration Sydney | water damaged ceiling repair; flood damaged floor replacement; mould after leak | Homepage owns 'living room renovations Sydney'. Emergency drying/extraction only if actually offered; otherwise frame as rebuild after water damage. | Images: assets/images/services/living-room-water-damage-restoration/ (4 supplied) |
| 25 | `/services/living-room-extension/` | Living room extension | Service (sub-service) | Core | `/services/` | living room extension Sydney | family room extension; rear living extension; sunroom addition | Homepage owns 'living room renovations Sydney'. Needs DA/CDC content; links to the council guide for the how-to. | Images: assets/images/services/living-room-extension/ (4 supplied) |
| 26 | `/services/apartment-living-room-renovations/` | Apartment and strata living room renovations | Service (sub-service) | Core | `/services/` | apartment renovations Sydney | strata renovation Sydney; unit living room renovation; apartment flooring acoustic rules | Homepage owns 'living room renovations Sydney'. Strata by-law approval how-to belongs to the strata guide. [No images supplied yet] | [BUSINESS TO CONFIRM: service is offered; no images supplied yet] |
| 27 | `/services/heritage-living-room-restorations/` | Heritage and period living room restorations | Service (sub-service) | Core | `/services/` | heritage renovation Sydney | federation home living room restoration; terrace house renovation Sydney; ornate ceiling and cornice restoration | Homepage owns 'living room renovations Sydney'. Keep council/heritage approval how-to in the council guide. [No images supplied yet] | [BUSINESS TO CONFIRM: service is offered; no images supplied yet] |
| 28 | `/living-room-renovation-cost-sydney/` | Living room renovation cost Sydney | Cost / pricing page | Core | `/` | living room renovation cost Sydney | how much does a living room renovation cost; living room renovation price per m2 Sydney; renovation budget | Once live: trim the homepage cost section to a short summary + link here. | - |
| 29 | `/areas/` | Service areas hub | Location hub (main location) | Core | `/` | areas we service in Sydney (navigational) | Sydney suburbs we renovate in; service area map | Not a keyword page: Sydney-level money terms stay on the homepage. Map + list of regions + links. | - |
| 30 | `/areas/parramatta/` | Living room renovations Parramatta | Location page | Core | `/areas/` | living room renovations Parramatta | living room renovation Parramatta; renovation builders Parramatta; suburbs: Parramatta, Harris Park, Westmead, North Parramatta, Rydalmere [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 31 | `/areas/north-sydney/` | Living room renovations North Sydney | Location page | Core | `/areas/` | living room renovations North Sydney | living room renovation North Sydney; renovation builders North Sydney; suburbs: North Sydney, Crows Nest, Neutral Bay, Cremorne, Kirribilli, Cammeray [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] North Sydney = Lower North Shore LGA; North Shore page = Upper North Shore, kept separate to avoid overlap. |
| 32 | `/areas/inner-west/` | Living room renovations Inner West | Location page | Core | `/areas/` | living room renovations Inner West | living room renovation Inner West; renovation builders Inner West; suburbs: Leichhardt, Balmain, Marrickville, Newtown, Annandale, Ashfield [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 33 | `/areas/eastern-suburbs/` | Living room renovations Eastern Suburbs | Location page | Core | `/areas/` | living room renovations Eastern Suburbs | living room renovation Eastern Suburbs; renovation builders Eastern Suburbs; suburbs: Bondi, Randwick, Paddington, Double Bay, Coogee, Woollahra [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 34 | `/areas/north-shore/` | Living room renovations Upper North Shore | Location page | Core | `/areas/` | living room renovations Upper North Shore | living room renovation Upper North Shore; renovation builders Upper North Shore; suburbs: Chatswood, Lindfield, Pymble, Turramurra, Wahroonga, Hornsby [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] North Sydney = Lower North Shore LGA; North Shore page = Upper North Shore, kept separate to avoid overlap. |
| 35 | `/areas/hills-district/` | Living room renovations Hills District | Location page | Core | `/areas/` | living room renovations Hills District | living room renovation Hills District; renovation builders Hills District; suburbs: Castle Hill, Baulkham Hills, Kellyville, Bella Vista, Norwest [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 36 | `/areas/northern-beaches/` | Living room renovations Northern Beaches | Location page | Core | `/areas/` | living room renovations Northern Beaches | living room renovation Northern Beaches; renovation builders Northern Beaches; suburbs: Manly, Dee Why, Mona Vale, Frenchs Forest, Avalon [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 37 | `/areas/sutherland-shire/` | Living room renovations Sutherland Shire | Location page | Core | `/areas/` | living room renovations Sutherland Shire | living room renovation Sutherland Shire; renovation builders Sutherland Shire; suburbs: Cronulla, Miranda, Caringbah, Sutherland, Engadine [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 38 | `/projects/` | Projects / portfolio | Portfolio hub | Core | `/` | living room renovation projects Sydney (portfolio, brand proof) | before and after living room renovations; our work | No money keyword. Each case study lives at /projects/[suburb]-[project-type]/ once real photos exist. | Case study slug pattern: /projects/[suburb]-[project-type]/, e.g. /projects/balmain-terrace-living-room/ (only for real jobs). |
| 39 | `/guides/` | Guides hub | Blog / guides hub | Outer | `/` | living room renovation guides (navigational) | renovation tips Sydney homeowners | Hub only; lists guides by topic. | - |
| 40 | `/guides/living-room-renovation-ideas/` | Living room renovation ideas | Guide (informational) | Outer | `/guides/` | living room renovation ideas | modern living room ideas Australia; small living room renovation ideas; living room makeover ideas | Informational only; links up to its commercial parent /services/ and never targets its money keyword. | Commercial parent: /services/ |
| 41 | `/guides/living-room-renovation-timeline/` | How long a living room renovation takes | Guide (informational) | Outer | `/guides/` | how long does a living room renovation take | renovation timeline; renovation process steps | Informational only; links up to its commercial parent /living-room-renovation-cost-sydney/ and never targets its money keyword. | Commercial parent: /living-room-renovation-cost-sydney/ |
| 42 | `/guides/council-approval-for-renovations-nsw/` | Council approval for renovations in NSW | Guide (informational) | Outer | `/guides/` | do I need council approval to renovate NSW | exempt development NSW; CDC vs DA; renovation without council approval | Informational only; links up to its commercial parent /services/open-plan-living-renovation/ and never targets its money keyword. | Commercial parent: /services/open-plan-living-renovation/ |
| 43 | `/guides/strata-renovation-approval-nsw/` | Strata renovation approval in NSW | Guide (informational) | Outer | `/guides/` | strata renovation approval NSW | cosmetic vs minor vs major renovations strata; strata by-law renovation; owners corporation approval | Informational only; links up to its commercial parent /services/apartment-living-room-renovations/ and never targets its money keyword. | Commercial parent: /services/apartment-living-room-renovations/ |
| 44 | `/guides/is-my-wall-load-bearing/` | How to tell if a wall is load bearing | Guide (informational) | Outer | `/guides/` | how to tell if a wall is load bearing | load bearing wall removal cost; structural engineer for wall removal | Informational only; links up to its commercial parent /services/open-plan-living-renovation/ and never targets its money keyword. | Commercial parent: /services/open-plan-living-renovation/ |
| 45 | `/guides/best-flooring-for-living-rooms/` | Best flooring for living rooms | Guide (informational) | Outer | `/guides/` | best flooring for living room | hybrid vs laminate vs timber; flooring for apartments acoustic; pet-friendly flooring | Informational only; links up to its commercial parent /services/living-room-flooring-installation/ and never targets its money keyword. | Commercial parent: /services/living-room-flooring-installation/ |
| 46 | `/guides/asbestos-in-home-renovations-nsw/` | Asbestos in older Sydney homes | Guide (informational) | Outer | `/guides/` | asbestos in home renovations NSW | asbestos in walls and ceilings; asbestos testing before renovation | Informational only; links up to its commercial parent /services/ and never targets its money keyword. | Commercial parent: /services/ |
| 47 | `/guides/how-to-choose-a-renovation-builder-nsw/` | How to choose a renovation builder | Guide (informational) | Outer | `/guides/` | how to choose a renovation builder NSW | check builder licence NSW; home building compensation fund; renovation contract NSW | Informational only; links up to its commercial parent /about/ and never targets its money keyword. | Commercial parent: /about/ |

## 4. Internal link map

Every page also links to `/` (logo + breadcrumb) and `/contact/` (CTA). Anchors are unique per target page; never use one anchor for two pages, and never use a page's own primary keyword to link elsewhere.

| URL | Links out to | Linked from | Anchors to use for this page |
|---|---|---|---|
| `/` | `/about/`, `/contact/`, `/services/`, `/areas/`, `/projects/`, `/guides/`, `/living-room-renovation-cost-sydney/`, `/services/open-plan-living-renovation/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-tiling/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/services/living-room-lighting-installation/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-window-replacement/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/`, `/services/living-room-structural-repairs/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-extension/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/areas/parramatta/`, `/areas/north-sydney/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/hills-district/` | `/about/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/contact/`, `/guides/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/strata-renovation-approval-nsw/`, `/living-room-renovation-cost-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/`, `/terms/` | Living Room Renovations Sydney (brand); home; our Sydney living room renovation team |
| `/about/` | `/`, `/services/`, `/projects/`, `/contact/` | `/`, `/guides/how-to-choose-a-renovation-builder-nsw/` | about our team; who we are; our licences and insurance |
| `/contact/` | `/`, `/services/`, `/areas/`, `/privacy-policy/`, `/terms/` | `/`, `/about/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/living-room-renovation-timeline/`, `/living-room-renovation-cost-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/`, `/terms/` | contact us; book a free measure and quote; request a quote |
| `/privacy-policy/` | `/`, `/contact/` | `/contact/` | privacy policy |
| `/terms/` | `/`, `/contact/` | `/contact/` | website terms |
| `/services/` | `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/areas/`, `/services/open-plan-living-renovation/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-flooring-installation/`, `/services/living-room-floor-tiling/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-plastering/`, `/services/living-room-painting/`, `/services/living-room-lighting-installation/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-window-replacement/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/`, `/services/living-room-structural-repairs/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-extension/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/` | `/`, `/about/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/contact/`, `/guides/`, `/guides/living-room-renovation-timeline/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | all our services; living room renovation services; full list of services |
| `/services/open-plan-living-renovation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-wall-removal/`, `/services/living-room-flooring-installation/`, `/services/living-room-lighting-installation/`, `/guides/council-approval-for-renovations-nsw/` | `/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/is-my-wall-load-bearing/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/living-room-door-replacement/`, `/services/living-room-extension/`, `/services/living-room-wall-removal/` | open-plan living renovations; opening up your living area |
| `/services/living-room-wall-removal/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/open-plan-living-renovation/`, `/services/living-room-structural-repairs/`, `/guides/is-my-wall-load-bearing/` | `/`, `/services/`, `/services/living-room-structural-repairs/`, `/services/open-plan-living-renovation/` | wall removal; taking out a wall safely |
| `/services/living-room-wall-renovation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-plastering/`, `/services/living-room-painting/` | `/`, `/services/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-plastering/` | wall renovations; relining and rebuilding walls |
| `/services/living-room-feature-wall-installation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-lighting-installation/`, `/services/living-room-wall-renovation/` | `/`, `/services/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-wall-renovation/` | feature walls; a statement feature wall |
| `/services/living-room-custom-cabinetry/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/guides/living-room-renovation-ideas/` | `/`, `/guides/living-room-renovation-ideas/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/` | custom cabinetry; built-in TV units and joinery |
| `/services/living-room-flooring-installation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-floor-tiling/`, `/guides/best-flooring-for-living-rooms/`, `/services/apartment-living-room-renovations/` | `/`, `/guides/best-flooring-for-living-rooms/`, `/guides/strata-renovation-approval-nsw/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/living-room-floor-tiling/`, `/services/living-room-water-damage-restoration/`, `/services/open-plan-living-renovation/` | flooring installation; new timber or hybrid floors |
| `/services/living-room-floor-tiling/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-flooring-installation/`, `/guides/best-flooring-for-living-rooms/` | `/`, `/services/`, `/services/living-room-flooring-installation/` | floor tiling; tiled living room floors |
| `/services/living-room-ceiling-renovation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-plastering/`, `/services/living-room-lighting-installation/`, `/services/living-room-insulation-installation/` | `/`, `/services/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-plastering/` | ceiling renovations; replacing an old ceiling |
| `/services/living-room-plastering/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-painting/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-wall-renovation/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-painting/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/` | plastering; plaster and cornice repairs |
| `/services/living-room-painting/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-plastering/`, `/services/living-room-feature-wall-installation/`, `/living-room-renovation-cost-sydney/` | `/`, `/services/`, `/services/living-room-plastering/`, `/services/living-room-wall-renovation/` | living room painting; interior painting |
| `/services/living-room-lighting-installation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-feature-wall-installation/` | `/`, `/guides/living-room-renovation-ideas/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-feature-wall-installation/`, `/services/open-plan-living-renovation/` | lighting installation; new downlights and feature lighting |
| `/services/living-room-electrical-upgrades/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-lighting-installation/`, `/services/living-room-custom-cabinetry/` | `/`, `/services/`, `/services/living-room-lighting-installation/` | electrical upgrades; extra power and data points |
| `/services/living-room-fireplace-renovation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-custom-cabinetry/`, `/services/heritage-living-room-restorations/`, `/services/living-room-feature-wall-installation/` | `/`, `/guides/living-room-renovation-ideas/`, `/services/`, `/services/heritage-living-room-restorations/`, `/services/living-room-custom-cabinetry/` | fireplace renovations; updating your fireplace |
| `/services/living-room-window-replacement/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/` | `/`, `/services/`, `/services/living-room-door-replacement/`, `/services/living-room-insulation-installation/` | window replacement; new double-glazed windows |
| `/services/living-room-door-replacement/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | `/`, `/services/`, `/services/living-room-window-replacement/` | door replacement; new sliding or french doors |
| `/services/living-room-insulation-installation/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-window-replacement/`, `/services/apartment-living-room-renovations/` | `/`, `/services/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-window-replacement/` | insulation installation; better insulation and soundproofing |
| `/services/living-room-structural-repairs/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-wall-removal/`, `/services/living-room-water-damage-restoration/`, `/guides/is-my-wall-load-bearing/` | `/`, `/services/`, `/services/living-room-wall-removal/`, `/services/living-room-water-damage-restoration/` | structural repairs; fixing cracks and sagging floors |
| `/services/living-room-water-damage-restoration/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-structural-repairs/`, `/services/living-room-plastering/`, `/services/living-room-flooring-installation/` | `/`, `/services/`, `/services/living-room-structural-repairs/` | water damage restoration; repairing water-damaged rooms |
| `/services/living-room-extension/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/council-approval-for-renovations-nsw/`, `/services/open-plan-living-renovation/`, `/living-room-renovation-cost-sydney/` | `/`, `/guides/council-approval-for-renovations-nsw/`, `/services/` | living room extensions; adding a family room |
| `/services/apartment-living-room-renovations/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/strata-renovation-approval-nsw/`, `/services/living-room-flooring-installation/`, `/areas/north-sydney/`, `/areas/eastern-suburbs/` | `/`, `/guides/strata-renovation-approval-nsw/`, `/services/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/` | apartment and strata renovations; renovating a unit living room |
| `/services/heritage-living-room-restorations/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/council-approval-for-renovations-nsw/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/services/living-room-fireplace-renovation/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/council-approval-for-renovations-nsw/`, `/services/`, `/services/living-room-fireplace-renovation/` | heritage and period restorations; restoring a federation or terrace living room |
| `/living-room-renovation-cost-sydney/` | `/`, `/services/`, `/contact/`, `/services/open-plan-living-renovation/`, `/services/living-room-flooring-installation/`, `/services/living-room-custom-cabinetry/`, `/guides/living-room-renovation-timeline/` | `/`, `/guides/`, `/guides/living-room-renovation-timeline/`, `/services/`, `/services/living-room-extension/`, `/services/living-room-painting/` | living room renovation costs; what a renovation costs in Sydney; pricing guide |
| `/areas/` | `/`, `/contact/`, `/services/`, `/areas/parramatta/`, `/areas/north-sydney/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/hills-district/`, `/areas/northern-beaches/`, `/areas/sutherland-shire/` | `/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/contact/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | areas we service; Sydney service areas; see every area we cover |
| `/areas/parramatta/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/hills-district/`, `/areas/inner-west/` | `/`, `/areas/`, `/areas/hills-district/`, `/areas/inner-west/` | renovations in Parramatta; our Parramatta work |
| `/areas/north-sydney/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/north-shore/`, `/areas/northern-beaches/` | `/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/northern-beaches/`, `/guides/strata-renovation-approval-nsw/`, `/services/apartment-living-room-renovations/` | renovations in North Sydney; our North Sydney work |
| `/areas/inner-west/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/eastern-suburbs/`, `/areas/parramatta/` | `/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/services/heritage-living-room-restorations/` | renovations in Inner West; our Inner West work |
| `/areas/eastern-suburbs/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/inner-west/`, `/areas/north-sydney/` | `/`, `/areas/`, `/areas/inner-west/`, `/areas/sutherland-shire/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/` | renovations in Eastern Suburbs; our Eastern Suburbs work |
| `/areas/north-shore/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/north-sydney/`, `/areas/hills-district/` | `/`, `/areas/`, `/areas/hills-district/`, `/areas/north-sydney/`, `/areas/northern-beaches/` | renovations in Upper North Shore; our Upper North Shore work |
| `/areas/hills-district/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/parramatta/`, `/areas/north-shore/` | `/`, `/areas/`, `/areas/north-shore/`, `/areas/parramatta/` | renovations in Hills District; our Hills District work |
| `/areas/northern-beaches/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/north-sydney/`, `/areas/north-shore/` | `/areas/`, `/areas/north-sydney/` | renovations in Northern Beaches; our Northern Beaches work |
| `/areas/sutherland-shire/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/eastern-suburbs/`, `/areas/inner-west/` | `/areas/` | renovations in Sutherland Shire; our Sutherland Shire work |
| `/projects/` | `/`, `/services/`, `/areas/`, `/contact/` | `/`, `/about/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/living-room-renovation-ideas/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-ceiling-renovation/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-door-replacement/`, `/services/living-room-electrical-upgrades/`, `/services/living-room-extension/`, `/services/living-room-feature-wall-installation/`, `/services/living-room-fireplace-renovation/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/`, `/services/living-room-insulation-installation/`, `/services/living-room-lighting-installation/`, `/services/living-room-painting/`, `/services/living-room-plastering/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/`, `/services/living-room-wall-renovation/`, `/services/living-room-water-damage-restoration/`, `/services/living-room-window-replacement/`, `/services/open-plan-living-renovation/` | recent projects; before-and-after photos; see our work |
| `/guides/` | `/`, `/services/`, `/living-room-renovation-cost-sydney/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/strata-renovation-approval-nsw/`, `/guides/is-my-wall-load-bearing/`, `/guides/best-flooring-for-living-rooms/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/strata-renovation-approval-nsw/` | renovation guides; homeowner guides; read our guides |
| `/guides/living-room-renovation-ideas/` | `/`, `/guides/`, `/services/living-room-custom-cabinetry/`, `/services/living-room-lighting-installation/`, `/services/living-room-fireplace-renovation/`, `/projects/` | `/guides/`, `/services/living-room-custom-cabinetry/` | living room renovation ideas; design ideas |
| `/guides/living-room-renovation-timeline/` | `/`, `/guides/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/contact/` | `/guides/`, `/living-room-renovation-cost-sydney/` | how long a living room renovation takes; typical renovation timeline |
| `/guides/council-approval-for-renovations-nsw/` | `/`, `/guides/`, `/services/open-plan-living-renovation/`, `/services/living-room-extension/`, `/services/heritage-living-room-restorations/` | `/guides/`, `/guides/is-my-wall-load-bearing/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extension/`, `/services/open-plan-living-renovation/` | council approval for renovations in NSW; when council approval is needed |
| `/guides/strata-renovation-approval-nsw/` | `/`, `/guides/`, `/services/apartment-living-room-renovations/`, `/services/living-room-flooring-installation/`, `/areas/north-sydney/` | `/guides/`, `/guides/best-flooring-for-living-rooms/`, `/services/apartment-living-room-renovations/` | strata renovation approval in NSW; getting strata approval |
| `/guides/is-my-wall-load-bearing/` | `/`, `/guides/`, `/services/open-plan-living-renovation/`, `/guides/council-approval-for-renovations-nsw/` | `/guides/`, `/services/living-room-structural-repairs/`, `/services/living-room-wall-removal/` | how to tell if a wall is load bearing; checking a load-bearing wall |
| `/guides/best-flooring-for-living-rooms/` | `/`, `/guides/`, `/services/living-room-flooring-installation/`, `/guides/strata-renovation-approval-nsw/` | `/guides/`, `/services/living-room-floor-tiling/`, `/services/living-room-flooring-installation/` | best flooring for living rooms; comparing flooring types |
| `/guides/asbestos-in-home-renovations-nsw/` | `/`, `/guides/`, `/services/living-room-plastering/`, `/services/heritage-living-room-restorations/`, `/contact/` | `/guides/` | asbestos in older Sydney homes; asbestos risks in older homes |
| `/guides/how-to-choose-a-renovation-builder-nsw/` | `/`, `/guides/`, `/about/`, `/contact/`, `/projects/` | `/guides/` | how to choose a renovation builder; choosing the right builder |

## 5. Publishing calendar

Batch 1 (base pages, publish together with the homepage): items 1-5 below. Then one page a day in this order; each new page gets its links added in and out the same day, and moves off the "link when published" list.

1. `/about/` (About us)
2. `/contact/` (Contact and free quote)
3. `/services/` (Services hub)
4. `/areas/` (Service areas hub)
5. `/projects/` (Projects / portfolio)
6. `/living-room-renovation-cost-sydney/` (Living room renovation cost Sydney)
7. `/services/open-plan-living-renovation/` (Open-plan living renovation)
8. `/services/living-room-wall-removal/` (Living room wall removal)
9. `/services/living-room-wall-renovation/` (Living room wall renovation)
10. `/services/living-room-feature-wall-installation/` (Feature wall installation)
11. `/services/living-room-custom-cabinetry/` (Custom cabinetry and TV units)
12. `/services/living-room-flooring-installation/` (Flooring installation)
13. `/services/living-room-floor-tiling/` (Floor tiling)
14. `/services/living-room-ceiling-renovation/` (Ceiling renovation)
15. `/services/living-room-plastering/` (Plastering)
16. `/services/living-room-painting/` (Painting)
17. `/areas/parramatta/` (Living room renovations Parramatta)
18. `/areas/north-sydney/` (Living room renovations North Sydney)
19. `/areas/inner-west/` (Living room renovations Inner West)
20. `/areas/eastern-suburbs/` (Living room renovations Eastern Suburbs)
21. `/areas/north-shore/` (Living room renovations Upper North Shore)
22. `/areas/hills-district/` (Living room renovations Hills District)
23. `/services/living-room-lighting-installation/` (Lighting installation)
24. `/services/living-room-electrical-upgrades/` (Electrical upgrades)
25. `/services/living-room-fireplace-renovation/` (Fireplace renovation)
26. `/services/living-room-window-replacement/` (Window replacement)
27. `/services/living-room-door-replacement/` (Door replacement)
28. `/services/living-room-insulation-installation/` (Insulation installation)
29. `/services/living-room-structural-repairs/` (Structural repairs)
30. `/services/living-room-water-damage-restoration/` (Water damage restoration)
31. `/services/living-room-extension/` (Living room extension)
32. `/services/apartment-living-room-renovations/` (Apartment and strata living room renovations)
33. `/services/heritage-living-room-restorations/` (Heritage and period living room restorations)
34. `/areas/northern-beaches/` (Living room renovations Northern Beaches)
35. `/areas/sutherland-shire/` (Living room renovations Sutherland Shire)
36. `/guides/` (Guides hub)
37. `/guides/living-room-renovation-ideas/` (Living room renovation ideas)
38. `/guides/living-room-renovation-timeline/` (How long a living room renovation takes)
39. `/guides/council-approval-for-renovations-nsw/` (Council approval for renovations in NSW)
40. `/guides/strata-renovation-approval-nsw/` (Strata renovation approval in NSW)
41. `/guides/is-my-wall-load-bearing/` (How to tell if a wall is load bearing)
42. `/guides/best-flooring-for-living-rooms/` (Best flooring for living rooms)
43. `/guides/asbestos-in-home-renovations-nsw/` (Asbestos in older Sydney homes)
44. `/guides/how-to-choose-a-renovation-builder-nsw/` (How to choose a renovation builder)
45. `/privacy-policy/` (Privacy policy)
46. `/terms/` (Website terms)

## 6. Link when published

All pages, including the homepage, are blank files for now. The earlier finished homepage is kept on branch `claude/project-thread-a9ls23`. Add each page's links (section 4) when it goes live.
