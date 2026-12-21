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
│   │   └── .gitkeep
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
│   ├── built-in-tv-units-and-joinery/
│   │   └── index.html
│   ├── fireplace-renovations/
│   │   └── index.html
│   ├── heritage-living-room-restorations/
│   │   └── index.html
│   ├── living-room-extensions/
│   │   └── index.html
│   ├── living-room-flooring/
│   │   └── index.html
│   ├── living-room-lighting-and-electrical/
│   │   └── index.html
│   ├── open-plan-living-conversions/
│   │   └── index.html
│   ├── painting-and-plastering/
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
| 7 | `/services/open-plan-living-conversions/` | Open-plan living conversions | Service (sub-service) | Core | `/services/` | open plan living conversion Sydney | wall removal living room Sydney; knock down wall between kitchen and living room; open plan renovation | Homepage owns 'living room renovations Sydney'. Informational 'is my wall load bearing' belongs to the guide. | [BUSINESS TO CONFIRM: service is offered] |
| 8 | `/services/built-in-tv-units-and-joinery/` | Built-in TV units and joinery | Service (sub-service) | Core | `/services/` | built in TV unit Sydney | custom TV cabinets Sydney; living room joinery Sydney; built-in shelving; media wall | Homepage owns 'living room renovations Sydney'. Not 'living room ideas' (ideas guide). | [BUSINESS TO CONFIRM: service is offered] |
| 9 | `/services/living-room-flooring/` | Living room flooring | Service (sub-service) | Core | `/services/` | living room flooring installation Sydney | timber flooring living room; hybrid / engineered flooring installers Sydney; floor sanding and polishing | Homepage owns 'living room renovations Sydney'. 'Best flooring for living rooms' comparison belongs to the guide. | [BUSINESS TO CONFIRM: service is offered] |
| 10 | `/services/apartment-living-room-renovations/` | Apartment and strata living room renovations | Service (sub-service) | Core | `/services/` | apartment renovations Sydney | strata renovation Sydney; unit living room renovation; apartment flooring acoustic rules | Homepage owns 'living room renovations Sydney'. Strata by-law approval how-to belongs to the strata guide. | [BUSINESS TO CONFIRM: service is offered] |
| 11 | `/services/heritage-living-room-restorations/` | Heritage and period living room restorations | Service (sub-service) | Core | `/services/` | heritage renovation Sydney | federation home living room restoration; terrace house renovation Sydney; ornate ceiling and cornice restoration | Homepage owns 'living room renovations Sydney'. Keep council/heritage approval how-to in the council guide. | [BUSINESS TO CONFIRM: service is offered] |
| 12 | `/services/fireplace-renovations/` | Fireplace renovations | Service (sub-service) | Core | `/services/` | fireplace renovation Sydney | fireplace makeover; gas fireplace installation Sydney; fireplace removal | Homepage owns 'living room renovations Sydney'. - | [BUSINESS TO CONFIRM: service is offered] |
| 13 | `/services/living-room-lighting-and-electrical/` | Lighting and electrical upgrades | Service (sub-service) | Core | `/services/` | living room lighting installation Sydney | downlights installation; feature lighting; power points and data for living rooms | Homepage owns 'living room renovations Sydney'. Lighting 'ideas' stay in the ideas guide. | [BUSINESS TO CONFIRM: service is offered] |
| 14 | `/services/painting-and-plastering/` | Painting and plastering | Service (sub-service) | Core | `/services/` | living room painting and plastering Sydney | plaster repairs; cornice replacement; interior painting living room | Homepage owns 'living room renovations Sydney'. Do not target generic 'painters Sydney' (too broad, different business type). | [BUSINESS TO CONFIRM: service is offered] |
| 15 | `/services/living-room-extensions/` | Living room extensions | Service (sub-service) | Core | `/services/` | living room extension Sydney | family room extension; rear living extension cost; sunroom addition | Homepage owns 'living room renovations Sydney'. Confirm this service is offered before publishing; needs DA/CDC content. | [BUSINESS TO CONFIRM: service is offered] |
| 16 | `/living-room-renovation-cost-sydney/` | Living room renovation cost Sydney | Cost / pricing page | Core | `/` | living room renovation cost Sydney | how much does a living room renovation cost; living room renovation price per m2 Sydney; renovation budget | Once live: trim the homepage cost section to a short summary + link here. | - |
| 17 | `/areas/` | Service areas hub | Location hub (main location) | Core | `/` | areas we service in Sydney (navigational) | Sydney suburbs we renovate in; service area map | Not a keyword page: Sydney-level money terms stay on the homepage. Map + list of regions + links. | - |
| 18 | `/areas/parramatta/` | Living room renovations Parramatta | Location page | Core | `/areas/` | living room renovations Parramatta | living room renovation Parramatta; renovation builders Parramatta; suburbs: Parramatta, Harris Park, Westmead, North Parramatta, Rydalmere [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 19 | `/areas/north-sydney/` | Living room renovations North Sydney | Location page | Core | `/areas/` | living room renovations North Sydney | living room renovation North Sydney; renovation builders North Sydney; suburbs: North Sydney, Crows Nest, Neutral Bay, Cremorne, Kirribilli, Cammeray [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] North Sydney = Lower North Shore LGA; North Shore page = Upper North Shore, kept separate to avoid overlap. |
| 20 | `/areas/inner-west/` | Living room renovations Inner West | Location page | Core | `/areas/` | living room renovations Inner West | living room renovation Inner West; renovation builders Inner West; suburbs: Leichhardt, Balmain, Marrickville, Newtown, Annandale, Ashfield [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 21 | `/areas/eastern-suburbs/` | Living room renovations Eastern Suburbs | Location page | Core | `/areas/` | living room renovations Eastern Suburbs | living room renovation Eastern Suburbs; renovation builders Eastern Suburbs; suburbs: Bondi, Randwick, Paddington, Double Bay, Coogee, Woollahra [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 22 | `/areas/north-shore/` | Living room renovations Upper North Shore | Location page | Core | `/areas/` | living room renovations Upper North Shore | living room renovation Upper North Shore; renovation builders Upper North Shore; suburbs: Chatswood, Lindfield, Pymble, Turramurra, Wahroonga, Hornsby [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] North Sydney = Lower North Shore LGA; North Shore page = Upper North Shore, kept separate to avoid overlap. |
| 23 | `/areas/hills-district/` | Living room renovations Hills District | Location page | Core | `/areas/` | living room renovations Hills District | living room renovation Hills District; renovation builders Hills District; suburbs: Castle Hill, Baulkham Hills, Kellyville, Bella Vista, Norwest [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 24 | `/areas/northern-beaches/` | Living room renovations Northern Beaches | Location page | Core | `/areas/` | living room renovations Northern Beaches | living room renovation Northern Beaches; renovation builders Northern Beaches; suburbs: Manly, Dee Why, Mona Vale, Frenchs Forest, Avalon [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 25 | `/areas/sutherland-shire/` | Living room renovations Sutherland Shire | Location page | Core | `/areas/` | living room renovations Sutherland Shire | living room renovation Sutherland Shire; renovation builders Sutherland Shire; suburbs: Cronulla, Miranda, Caringbah, Sutherland, Engadine [confirm] | Only this region's terms. No other region's suburbs in title/H1. Must hold unique local info (housing stock, council, strata mix, real local projects) or it fails the page-deserving test. | [BUSINESS TO CONFIRM: area actually served] |
| 26 | `/projects/` | Projects / portfolio | Portfolio hub | Core | `/` | living room renovation projects Sydney (portfolio, brand proof) | before and after living room renovations; our work | No money keyword. Each case study lives at /projects/[suburb]-[project-type]/ once real photos exist. | Case study slug pattern: /projects/[suburb]-[project-type]/, e.g. /projects/balmain-terrace-living-room/ (only for real jobs). |
| 27 | `/guides/` | Guides hub | Blog / guides hub | Outer | `/` | living room renovation guides (navigational) | renovation tips Sydney homeowners | Hub only; lists guides by topic. | - |
| 28 | `/guides/living-room-renovation-ideas/` | Living room renovation ideas | Guide (informational) | Outer | `/guides/` | living room renovation ideas | modern living room ideas Australia; small living room renovation ideas; living room makeover ideas | Informational only; links up to its commercial parent /services/ and never targets its money keyword. | Commercial parent: /services/ |
| 29 | `/guides/living-room-renovation-timeline/` | How long a living room renovation takes | Guide (informational) | Outer | `/guides/` | how long does a living room renovation take | renovation timeline; renovation process steps | Informational only; links up to its commercial parent /living-room-renovation-cost-sydney/ and never targets its money keyword. | Commercial parent: /living-room-renovation-cost-sydney/ |
| 30 | `/guides/council-approval-for-renovations-nsw/` | Council approval for renovations in NSW | Guide (informational) | Outer | `/guides/` | do I need council approval to renovate NSW | exempt development NSW; CDC vs DA; renovation without council approval | Informational only; links up to its commercial parent /services/open-plan-living-conversions/ and never targets its money keyword. | Commercial parent: /services/open-plan-living-conversions/ |
| 31 | `/guides/strata-renovation-approval-nsw/` | Strata renovation approval in NSW | Guide (informational) | Outer | `/guides/` | strata renovation approval NSW | cosmetic vs minor vs major renovations strata; strata by-law renovation; owners corporation approval | Informational only; links up to its commercial parent /services/apartment-living-room-renovations/ and never targets its money keyword. | Commercial parent: /services/apartment-living-room-renovations/ |
| 32 | `/guides/is-my-wall-load-bearing/` | How to tell if a wall is load bearing | Guide (informational) | Outer | `/guides/` | how to tell if a wall is load bearing | load bearing wall removal cost; structural engineer for wall removal | Informational only; links up to its commercial parent /services/open-plan-living-conversions/ and never targets its money keyword. | Commercial parent: /services/open-plan-living-conversions/ |
| 33 | `/guides/best-flooring-for-living-rooms/` | Best flooring for living rooms | Guide (informational) | Outer | `/guides/` | best flooring for living room | hybrid vs laminate vs timber; flooring for apartments acoustic; pet-friendly flooring | Informational only; links up to its commercial parent /services/living-room-flooring/ and never targets its money keyword. | Commercial parent: /services/living-room-flooring/ |
| 34 | `/guides/asbestos-in-home-renovations-nsw/` | Asbestos in older Sydney homes | Guide (informational) | Outer | `/guides/` | asbestos in home renovations NSW | asbestos in walls and ceilings; asbestos testing before renovation | Informational only; links up to its commercial parent /services/ and never targets its money keyword. | Commercial parent: /services/ |
| 35 | `/guides/how-to-choose-a-renovation-builder-nsw/` | How to choose a renovation builder | Guide (informational) | Outer | `/guides/` | how to choose a renovation builder NSW | check builder licence NSW; home building compensation fund; renovation contract NSW | Informational only; links up to its commercial parent /about/ and never targets its money keyword. | Commercial parent: /about/ |

## 4. Internal link map

Every page also links to `/` (logo + breadcrumb) and `/contact/` (CTA). Anchors are unique per target page; never use one anchor for two pages, and never use a page's own primary keyword to link elsewhere.

| URL | Links out to | Linked from | Anchors to use for this page |
|---|---|---|---|
| `/` | `/about/`, `/contact/`, `/services/`, `/areas/`, `/projects/`, `/guides/`, `/living-room-renovation-cost-sydney/`, `/services/open-plan-living-conversions/`, `/services/built-in-tv-units-and-joinery/`, `/services/living-room-flooring/`, `/services/apartment-living-room-renovations/`, `/areas/parramatta/`, `/areas/north-sydney/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/hills-district/` | `/about/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/contact/`, `/guides/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/strata-renovation-approval-nsw/`, `/living-room-renovation-cost-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/built-in-tv-units-and-joinery/`, `/services/fireplace-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extensions/`, `/services/living-room-flooring/`, `/services/living-room-lighting-and-electrical/`, `/services/open-plan-living-conversions/`, `/services/painting-and-plastering/`, `/terms/` | Living Room Renovations Sydney (brand); home; our Sydney living room renovation team |
| `/about/` | `/`, `/services/`, `/projects/`, `/contact/` | `/`, `/guides/how-to-choose-a-renovation-builder-nsw/` | about our team; who we are; our licences and insurance |
| `/contact/` | `/`, `/services/`, `/areas/`, `/privacy-policy/`, `/terms/` | `/`, `/about/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/living-room-renovation-timeline/`, `/living-room-renovation-cost-sydney/`, `/privacy-policy/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/built-in-tv-units-and-joinery/`, `/services/fireplace-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extensions/`, `/services/living-room-flooring/`, `/services/living-room-lighting-and-electrical/`, `/services/open-plan-living-conversions/`, `/services/painting-and-plastering/`, `/terms/` | contact us; book a free measure and quote; request a quote |
| `/privacy-policy/` | `/`, `/contact/` | `/contact/` | privacy policy |
| `/terms/` | `/`, `/contact/` | `/contact/` | website terms |
| `/services/` | `/`, `/contact/`, `/living-room-renovation-cost-sydney/`, `/areas/`, `/services/open-plan-living-conversions/`, `/services/built-in-tv-units-and-joinery/`, `/services/living-room-flooring/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/`, `/services/fireplace-renovations/`, `/services/living-room-lighting-and-electrical/`, `/services/painting-and-plastering/`, `/services/living-room-extensions/` | `/`, `/about/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/contact/`, `/guides/`, `/guides/living-room-renovation-timeline/`, `/living-room-renovation-cost-sydney/`, `/projects/`, `/services/apartment-living-room-renovations/`, `/services/built-in-tv-units-and-joinery/`, `/services/fireplace-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extensions/`, `/services/living-room-flooring/`, `/services/living-room-lighting-and-electrical/`, `/services/open-plan-living-conversions/`, `/services/painting-and-plastering/` | all our services; living room renovation services; full list of services |
| `/services/open-plan-living-conversions/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/is-my-wall-load-bearing/`, `/guides/council-approval-for-renovations-nsw/`, `/services/living-room-lighting-and-electrical/`, `/services/living-room-flooring/` | `/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/is-my-wall-load-bearing/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/living-room-extensions/`, `/services/living-room-flooring/`, `/services/living-room-lighting-and-electrical/` | open-plan conversions; removing a wall to open up the space |
| `/services/built-in-tv-units-and-joinery/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/living-room-lighting-and-electrical/`, `/services/fireplace-renovations/`, `/guides/living-room-renovation-ideas/` | `/`, `/guides/living-room-renovation-ideas/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/fireplace-renovations/`, `/services/living-room-lighting-and-electrical/` | built-in TV units; custom joinery and media walls |
| `/services/living-room-flooring/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/best-flooring-for-living-rooms/`, `/services/apartment-living-room-renovations/`, `/services/open-plan-living-conversions/` | `/`, `/guides/best-flooring-for-living-rooms/`, `/guides/strata-renovation-approval-nsw/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/open-plan-living-conversions/` | new flooring; living room flooring installation |
| `/services/apartment-living-room-renovations/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/strata-renovation-approval-nsw/`, `/services/living-room-flooring/`, `/areas/north-sydney/`, `/areas/eastern-suburbs/` | `/`, `/guides/strata-renovation-approval-nsw/`, `/services/`, `/services/living-room-flooring/` | apartment and strata renovations; renovating a unit living room |
| `/services/heritage-living-room-restorations/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/council-approval-for-renovations-nsw/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/services/fireplace-renovations/` | `/guides/asbestos-in-home-renovations-nsw/`, `/guides/council-approval-for-renovations-nsw/`, `/services/`, `/services/fireplace-renovations/`, `/services/painting-and-plastering/` | heritage and period restorations; restoring a federation or terrace living room |
| `/services/fireplace-renovations/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/built-in-tv-units-and-joinery/`, `/services/heritage-living-room-restorations/` | `/guides/living-room-renovation-ideas/`, `/services/`, `/services/built-in-tv-units-and-joinery/`, `/services/heritage-living-room-restorations/` | fireplace renovations; updating your fireplace |
| `/services/living-room-lighting-and-electrical/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/built-in-tv-units-and-joinery/`, `/services/open-plan-living-conversions/` | `/guides/living-room-renovation-ideas/`, `/services/`, `/services/built-in-tv-units-and-joinery/`, `/services/open-plan-living-conversions/` | lighting and electrical upgrades; new downlights and feature lighting |
| `/services/painting-and-plastering/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/services/heritage-living-room-restorations/`, `/living-room-renovation-cost-sydney/` | `/guides/asbestos-in-home-renovations-nsw/`, `/services/` | painting and plastering; wall and ceiling repairs |
| `/services/living-room-extensions/` | `/`, `/services/`, `/contact/`, `/projects/`, `/areas/`, `/guides/council-approval-for-renovations-nsw/`, `/services/open-plan-living-conversions/`, `/living-room-renovation-cost-sydney/` | `/guides/council-approval-for-renovations-nsw/`, `/services/` | living room extensions; adding a family room |
| `/living-room-renovation-cost-sydney/` | `/`, `/services/`, `/contact/`, `/services/open-plan-living-conversions/`, `/services/living-room-flooring/`, `/services/built-in-tv-units-and-joinery/`, `/guides/living-room-renovation-timeline/` | `/`, `/guides/`, `/guides/living-room-renovation-timeline/`, `/services/`, `/services/living-room-extensions/`, `/services/painting-and-plastering/` | living room renovation costs; what a renovation costs in Sydney; pricing guide |
| `/areas/` | `/`, `/contact/`, `/services/`, `/areas/parramatta/`, `/areas/north-sydney/`, `/areas/inner-west/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/hills-district/`, `/areas/northern-beaches/`, `/areas/sutherland-shire/` | `/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/contact/`, `/projects/`, `/services/`, `/services/apartment-living-room-renovations/`, `/services/built-in-tv-units-and-joinery/`, `/services/fireplace-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extensions/`, `/services/living-room-flooring/`, `/services/living-room-lighting-and-electrical/`, `/services/open-plan-living-conversions/`, `/services/painting-and-plastering/` | areas we service; Sydney service areas; see every area we cover |
| `/areas/parramatta/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/hills-district/`, `/areas/inner-west/` | `/`, `/areas/`, `/areas/hills-district/`, `/areas/inner-west/` | renovations in Parramatta; our Parramatta work |
| `/areas/north-sydney/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/north-shore/`, `/areas/northern-beaches/` | `/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/north-shore/`, `/areas/northern-beaches/`, `/guides/strata-renovation-approval-nsw/`, `/services/apartment-living-room-renovations/` | renovations in North Sydney; our North Sydney work |
| `/areas/inner-west/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/eastern-suburbs/`, `/areas/parramatta/` | `/`, `/areas/`, `/areas/eastern-suburbs/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/services/heritage-living-room-restorations/` | renovations in Inner West; our Inner West work |
| `/areas/eastern-suburbs/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/inner-west/`, `/areas/north-sydney/` | `/`, `/areas/`, `/areas/inner-west/`, `/areas/sutherland-shire/`, `/services/apartment-living-room-renovations/`, `/services/heritage-living-room-restorations/` | renovations in Eastern Suburbs; our Eastern Suburbs work |
| `/areas/north-shore/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/north-sydney/`, `/areas/hills-district/` | `/`, `/areas/`, `/areas/hills-district/`, `/areas/north-sydney/`, `/areas/northern-beaches/` | renovations in Upper North Shore; our Upper North Shore work |
| `/areas/hills-district/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/parramatta/`, `/areas/north-shore/` | `/`, `/areas/`, `/areas/north-shore/`, `/areas/parramatta/` | renovations in Hills District; our Hills District work |
| `/areas/northern-beaches/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/north-sydney/`, `/areas/north-shore/` | `/areas/`, `/areas/north-sydney/` | renovations in Northern Beaches; our Northern Beaches work |
| `/areas/sutherland-shire/` | `/`, `/areas/`, `/services/`, `/contact/`, `/projects/`, `/areas/eastern-suburbs/`, `/areas/inner-west/` | `/areas/` | renovations in Sutherland Shire; our Sutherland Shire work |
| `/projects/` | `/`, `/services/`, `/areas/`, `/contact/` | `/`, `/about/`, `/areas/eastern-suburbs/`, `/areas/hills-district/`, `/areas/inner-west/`, `/areas/north-shore/`, `/areas/north-sydney/`, `/areas/northern-beaches/`, `/areas/parramatta/`, `/areas/sutherland-shire/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/living-room-renovation-ideas/`, `/services/apartment-living-room-renovations/`, `/services/built-in-tv-units-and-joinery/`, `/services/fireplace-renovations/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extensions/`, `/services/living-room-flooring/`, `/services/living-room-lighting-and-electrical/`, `/services/open-plan-living-conversions/`, `/services/painting-and-plastering/` | recent projects; before-and-after photos; see our work |
| `/guides/` | `/`, `/services/`, `/living-room-renovation-cost-sydney/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/strata-renovation-approval-nsw/`, `/guides/is-my-wall-load-bearing/`, `/guides/best-flooring-for-living-rooms/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/` | `/`, `/guides/asbestos-in-home-renovations-nsw/`, `/guides/best-flooring-for-living-rooms/`, `/guides/council-approval-for-renovations-nsw/`, `/guides/how-to-choose-a-renovation-builder-nsw/`, `/guides/is-my-wall-load-bearing/`, `/guides/living-room-renovation-ideas/`, `/guides/living-room-renovation-timeline/`, `/guides/strata-renovation-approval-nsw/` | renovation guides; homeowner guides; read our guides |
| `/guides/living-room-renovation-ideas/` | `/`, `/guides/`, `/services/built-in-tv-units-and-joinery/`, `/services/living-room-lighting-and-electrical/`, `/services/fireplace-renovations/`, `/projects/` | `/guides/`, `/services/built-in-tv-units-and-joinery/` | living room renovation ideas; design ideas |
| `/guides/living-room-renovation-timeline/` | `/`, `/guides/`, `/living-room-renovation-cost-sydney/`, `/services/`, `/contact/` | `/guides/`, `/living-room-renovation-cost-sydney/` | how long a living room renovation takes; typical renovation timeline |
| `/guides/council-approval-for-renovations-nsw/` | `/`, `/guides/`, `/services/open-plan-living-conversions/`, `/services/living-room-extensions/`, `/services/heritage-living-room-restorations/` | `/guides/`, `/guides/is-my-wall-load-bearing/`, `/services/heritage-living-room-restorations/`, `/services/living-room-extensions/`, `/services/open-plan-living-conversions/` | council approval for renovations in NSW; when council approval is needed |
| `/guides/strata-renovation-approval-nsw/` | `/`, `/guides/`, `/services/apartment-living-room-renovations/`, `/services/living-room-flooring/`, `/areas/north-sydney/` | `/guides/`, `/guides/best-flooring-for-living-rooms/`, `/services/apartment-living-room-renovations/` | strata renovation approval in NSW; getting strata approval |
| `/guides/is-my-wall-load-bearing/` | `/`, `/guides/`, `/services/open-plan-living-conversions/`, `/guides/council-approval-for-renovations-nsw/` | `/guides/`, `/services/open-plan-living-conversions/` | how to tell if a wall is load bearing; checking a load-bearing wall |
| `/guides/best-flooring-for-living-rooms/` | `/`, `/guides/`, `/services/living-room-flooring/`, `/guides/strata-renovation-approval-nsw/` | `/guides/`, `/services/living-room-flooring/` | best flooring for living rooms; comparing flooring types |
| `/guides/asbestos-in-home-renovations-nsw/` | `/`, `/guides/`, `/services/painting-and-plastering/`, `/services/heritage-living-room-restorations/`, `/contact/` | `/guides/` | asbestos in older Sydney homes; asbestos risks in older homes |
| `/guides/how-to-choose-a-renovation-builder-nsw/` | `/`, `/guides/`, `/about/`, `/contact/`, `/projects/` | `/guides/` | how to choose a renovation builder; choosing the right builder |

## 5. Publishing calendar

Batch 1 (base pages, publish together with the homepage): items 1-5 below. Then one page a day in this order; each new page gets its links added in and out the same day, and moves off the "link when published" list.

1. `/about/` (About us)
2. `/contact/` (Contact and free quote)
3. `/services/` (Services hub)
4. `/areas/` (Service areas hub)
5. `/projects/` (Projects / portfolio)
6. `/living-room-renovation-cost-sydney/` (Living room renovation cost Sydney)
7. `/services/open-plan-living-conversions/` (Open-plan living conversions)
8. `/services/built-in-tv-units-and-joinery/` (Built-in TV units and joinery)
9. `/services/apartment-living-room-renovations/` (Apartment and strata living room renovations)
10. `/services/living-room-flooring/` (Living room flooring)
11. `/areas/parramatta/` (Living room renovations Parramatta)
12. `/areas/north-sydney/` (Living room renovations North Sydney)
13. `/areas/inner-west/` (Living room renovations Inner West)
14. `/areas/eastern-suburbs/` (Living room renovations Eastern Suburbs)
15. `/areas/north-shore/` (Living room renovations Upper North Shore)
16. `/areas/hills-district/` (Living room renovations Hills District)
17. `/services/heritage-living-room-restorations/` (Heritage and period living room restorations)
18. `/services/living-room-lighting-and-electrical/` (Lighting and electrical upgrades)
19. `/services/fireplace-renovations/` (Fireplace renovations)
20. `/services/painting-and-plastering/` (Painting and plastering)
21. `/services/living-room-extensions/` (Living room extensions)
22. `/areas/northern-beaches/` (Living room renovations Northern Beaches)
23. `/areas/sutherland-shire/` (Living room renovations Sutherland Shire)
24. `/guides/` (Guides hub)
25. `/guides/living-room-renovation-ideas/` (Living room renovation ideas)
26. `/guides/living-room-renovation-timeline/` (How long a living room renovation takes)
27. `/guides/council-approval-for-renovations-nsw/` (Council approval for renovations in NSW)
28. `/guides/strata-renovation-approval-nsw/` (Strata renovation approval in NSW)
29. `/guides/is-my-wall-load-bearing/` (How to tell if a wall is load bearing)
30. `/guides/best-flooring-for-living-rooms/` (Best flooring for living rooms)
31. `/guides/asbestos-in-home-renovations-nsw/` (Asbestos in older Sydney homes)
32. `/guides/how-to-choose-a-renovation-builder-nsw/` (How to choose a renovation builder)
33. `/privacy-policy/` (Privacy policy)
34. `/terms/` (Website terms)

## 6. Link when published

All pages, including the homepage, are blank files for now. The earlier finished homepage is kept on branch `claude/project-thread-a9ls23`. Add each page's links (section 4) when it goes live.
