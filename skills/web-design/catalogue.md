# Pattern catalogue

Every pattern in the demo library, with what it needs to work, what it suits and when to leave it alone. Use this with section 5 of `SKILL.md`: score every pattern on a shelf against the brief, never just the first few.

**The order within each shelf is alphabetical and means nothing.** A pattern that keeps winning across very different briefs is a sign the scoring is being bent towards it, not that it's the best pattern. No pattern is the default. If you notice you're about to pick the one you picked last time, or the first one you read, that's the bias this file exists to break: score it like the others.

How to read each entry:
- **Needs** is a hard gate. If the project doesn't have it (and can't get it), the pattern is out, however good it looks.
- **Suits** is the personality and kind of site it fits. Personalities used here: *calm*, *bold*, *playful*, *premium*, *technical*, *warm*, *editorial*.
- **Avoid when** lists the situations where it backfires.
- **Cost** is the performance and build cost: low, medium or high.

---

## Heroes (pick one)

| Pattern | Needs | Suits | Avoid when | Cost |
| --- | --- | --- | --- | --- |
| [`kinetic-type`](heroes/kinetic-type.html) | A short, strong line (3 to 8 words) that carries the brand on its own | Text-led brands, studios, agencies, manifestos, events; *bold*, *editorial*, *playful* | There's a great product photo that should lead; the line is long or generic | Low |
| [`media-switch`](heroes/media-switch.html) | 4–6 items, each with its own strong full-bleed photo and a one-line description | Walks, travel, venues with several rooms, collections, studios with a few projects; *calm*, *editorial*, *warm*, *premium* | Paid-traffic or single-goal pages; items without good photos; more than about six items | Medium |
| [`media-zoom-out`](heroes/media-zoom-out.html) | One excellent wide photo or video of a place or experience | Travel, hospitality, venues, events, property, outdoor brands; *calm*, *premium*, *warm* | The photo is average or stock; there's no single image that sums up the offer | Medium |
| [`particle-story`](heroes/particle-story.html) | An idea with three stages (scattered, understood, connected) and a subject whose outline people recognise from dots alone, such as a brain, a heart or a building | AI, software, consulting, research, anything with no product to photograph; *technical*, *bold*, *premium* | There's a real product or person to show; the page is paid traffic with one job; the shape would only be decoration | High |
| [`pinned-product`](heroes/pinned-product.html) | A product with 3 or 4 distinct features, modes or states you can show on the same object | Hardware, apps, SaaS, devices, anything with a "how it works"; *technical*, *premium* | The product has one feature; the page has one job (a landing page with a form) | Medium |
| [`split-hero`](heroes/split-hero.html) | Six or more strong project or product photos, and a list of names to go with them | Architects, photographers, studios, portfolios, collections; *editorial*, *calm*, *premium* | Fewer than six good images; most traffic is mobile (it becomes a plain stack) | Medium |
| [`subject-breaks-frame`](heroes/subject-breaks-frame.html) | One hero object or person, photographed well, that can be cropped huge (ideally a cut-out or on a dark or plain ground) | Physical products, food and drink, fashion, a founder or performer; *bold*, *premium*, *playful* | The product is abstract (software, a service); the only photo is busy or low resolution | Low |
| [`type-behind-subject`](heroes/type-behind-subject.html) | One strong portrait or product photo with a clean outline, a short name (4–8 letters), and a clip polygon traced for that exact photo | Photographers, coaches, performers, founders, single hero products; *bold*, *premium*, *editorial* | Photos change often or come from a CMS (each needs a new polygon); messy outlines like loose hair; long names | Low |

## Navigation (pick one)

| Pattern | Needs | Suits | Avoid when | Cost |
| --- | --- | --- | --- | --- |
| [`fullscreen-menu`](navigation/fullscreen-menu.html) | Three to six top-level pages, ideally with a photo for each | Brand-led sites, portfolios, hospitality, where browsing is part of the experience; *premium*, *editorial*, *playful* | People need to jump between many pages quickly; apps and tools | Low |
| [`hide-on-scroll`](navigation/hide-on-scroll.html) | Long pages people read top to bottom, often over a full-bleed hero | Content-heavy marketing sites, guides, blogs, long landing pages; *calm*, *warm*, *editorial*, any personality | The page is short. (A call to action in the nav is fine: the bar comes back the moment people scroll up, and on phones the main action can also sit in a sticky bottom bar) | Low |
| [`morphing-pill`](navigation/morphing-pill.html) | A short nav (three to five links plus one action) | Single-page sites, product launches, startups, apps; *technical*, *premium* | More than five items; warm, crafted, traditional or editorial brands (a floating pill reads as a tech startup); long reading pages, where hide-on-scroll gives the content more room | Low |
| [`moving-indicator`](navigation/moving-indicator.html) | Five or more sections or pages where knowing where you are matters | Multi-page sites, docs, dashboards, apps, services sites; *technical*, *calm* | A one-page site with two links | Low |

## Section transitions (pick zero to two, from different rows)

| Pattern | Needs | Suits | Avoid when | Cost |
| --- | --- | --- | --- | --- |
| [`before-after`](sections/before-after.html) | Real before and after photos taken from the same spot, plus job facts (area, material, price) | Trades, renovation, landscaping, cleaning, retrofits; *calm*, *warm* | No matched photo pairs; more than about four jobs; a short paid-traffic page with one job | Low |
| [`colour-shift`](sections/colour-shift.html) | Three to five sections with genuinely different moods or chapters, each with its own colour | Storytelling, brand stories, product ranges, seasons; *warm*, *editorial*, *playful* | The palette is strict three-colour with no room for section tints; dense data pages | Low |
| [`count-up`](sections/count-up.html) | Three or four real, specific numbers worth showing off (with units) | Impact reports, results, case studies, B2B, charities, recruitment; *technical*, *bold* | The numbers are vague, small or made up | Low |
| [`horizontal-scroll`](sections/horizontal-scroll.html) | A sequence of four to eight items in an order: steps, days, stages, a collection | Itineraries, processes, timelines, product lines; *playful*, *premium* | Items aren't a sequence; mostly mobile traffic (keep it short there) | Medium |
| [`line-draw`](sections/line-draw.html) | A real route, or a real series of figures with named points along it | Routes, journeys, energy or growth over a year, delivery networks; *technical*, *calm*, *editorial* | No real path or series behind it; mostly phone traffic where labels must be read; the page already has a pinned signature moment | Medium |
| [`stacked-plates`](sections/stacked-plates.html) | Three to five things that build on each other, each with a one or two word name, and one that matters most to put on top | How something is built, skills learned in order, a tech stack, materials; *technical*, *premium*, *bold* | The order doesn't matter (use `stacking-cards`); the detail has to be read off the plates; another pinned section sits next to it | Low |
| [`stacking-cards`](sections/stacking-cards.html) | Three to five offers of equal weight: courses, services, plans, case studies | Services, courses, agencies, pricing tiers; *bold*, *warm* | Items differ a lot in importance; more than five | Medium |
| [`text-fill`](sections/text-fill.html) | One strong statement of 40 to 90 words: a mission, a promise, an origin story | Makers, founders, mission-led brands, about pages; *editorial*, *calm* | There's nothing worth reading slowly; the copy is generic | Low |

## Micro-interactions (use where they fit the page's actions)

| Pattern | Needs | Suits | Avoid when | Cost |
| --- | --- | --- | --- | --- |
| [`add-to-bag`](interactions/add-to-bag.html) | Product photos, a visible bag or cart icon in the header, and an add action | Small shops, product pages, merch; *playful*, *warm*, *bold* | The cart icon isn't on screen; dense list or table views; B2B or bulk ordering; strictly *calm* or *technical* brands | Medium |
| [`card-expand`](interactions/card-expand.html) | A grid of items that each have a detail view: projects, products, people, roles | Portfolios, shops, team pages, job boards; any personality | Items have no detail worth opening; each needs its own URL for sharing and search (use real pages and a view transition) | Medium |
| [`magnetic-button`](interactions/magnetic-button.html) | One primary call to action that deserves attention, on a desktop-heavy audience | Marketing pages, launches, studios; *playful*, *bold*, *premium* | Mostly mobile traffic (no cursor); forms, apps and serious contexts | Low |
| [`popover-menu`](interactions/popover-menu.html) | Actions on data: export, share, filter, bulk actions, plus feedback after them | Apps, tools, dashboards, admin; *technical* | Marketing pages with no actions | Low |
| [`preloader`](interactions/preloader.html) | Heavy media that genuinely takes time, and a brand moment worth the wait | Film, music, fashion, events, award-entry sites; *bold*, *premium* | The page loads in under a second; landing pages paid for by the click; anything people visit often | Medium |
| [`save-confirm`](interactions/save-confirm.html) | Forms or settings that save, or something to copy | Apps, account pages, editors, any form; any personality | Nothing on the page saves or copies | Low |
| [`stamp`](interactions/stamp.html) | One decisive action that settles something (paid, accepted, approved, signed) and a document or card for it to land on | Invoicing, offers, approvals, certificates, recruitment offer accepted; *bold*, *playful*, *warm*, *editorial* | Routine actions repeated many times a session; strictly *calm* or *premium* products; destructive actions | Low |

## Footers (pick one)

| Pattern | Needs | Suits | Avoid when | Cost |
| --- | --- | --- | --- | --- |
| [`background-reveal`](footers/background-reveal.html) | One atmospheric photo and a closing line worth stopping on | Hospitality, travel, places, events; *calm*, *warm*, *premium* | No strong photo; text-heavy footers with many links | Medium |
| [`blurred-logo`](footers/blurred-logo.html) | A wordmark that works very large, ideally in the accent colour | Product brands, tech, studios with a strong name; *premium*, *technical* | Long or awkward names; low-end devices are common (backdrop blur) | High |
| [`frosted-glass`](footers/frosted-glass.html) | A closing call to action that's the main goal of the page | Studios, agencies, services, products where the ending is "get in touch"; *premium*, *calm* | No single closing action; low-end devices are common (backdrop blur) | High |
| [`hover-letters`](footers/hover-letters.html) | A short name (3 to 7 letters) and a photo per letter | Photographers, studios, restaurants, makers, portfolios; *playful*, *editorial* | Mostly mobile traffic (hover only); long names | Low |
| [`parallax-reveal`](footers/parallax-reveal.html) | A strong image or illustration at the end of the page whose colour the footer can take | Brands with a hero object or vehicle, illustrated brands, food; *warm*, *playful* | The last section is text; a light footer on a light page (no contrast to reveal) | Low |
| [`staircase`](footers/staircase.html) | A bold, geometric brand with strong blocks of colour | Logistics, construction, removals, finance, B2B services; *bold*, *technical* | Soft, organic or luxury brands | Low |
| [`stretching-letters`](footers/stretching-letters.html) | A short, punchy wordmark (3 to 8 letters) in a condensed face | Loud brands, creative studios, sport, music, streetwear; *bold*, *playful* | Calm, luxury or very serious brands; long names | Low |

---

## Quick routes by content

When you know what the project has, these narrow it down fast. They're starting points for scoring, not answers.

| The project has... | Look first at |
| --- | --- |
| One great product photo | `subject-breaks-frame` hero, `parallax-reveal` or `stretching-letters` footer |
| No good imagery at all | `kinetic-type` or `particle-story` hero, `text-fill` or `count-up` sections, `staircase` or `stretching-letters` footer |
| One great landscape or venue photo | `media-zoom-out` hero, `background-reveal` footer |
| Lots of project photos | `split-hero` hero, `card-expand`, `hover-letters` footer |
| A product with several features | `pinned-product` hero, `horizontal-scroll` or `stacking-cards` sections |
| Strong numbers | `count-up` section |
| Before and after photos of real work | `before-after` section |
| A route, journey or yearly series | `line-draw` section |
| A strong portrait and a short name | `type-behind-subject` hero |
| Several places or rooms, each with a great photo | `media-switch` hero |
| An invisible product or an idea (AI, software, advice) | `particle-story` hero, `stacked-plates` section |
| Steps that build on each other | `stacked-plates` section |
| A process or itinerary | `horizontal-scroll` section |
| A form or an app around it | `save-confirm`, `popover-menu`, `moving-indicator` nav, and no preloader |
