# Choosing: brief → site type → skills, look and motion

Read this once at the start of a build or review, before any other reference file. Section 1 makes the brief; the rest decides which skills run and which pattern files are worth opening, so everything else stays unread.

## 1. The brief

Do these in order and write each step's answer in the plan, briefly. They take a few minutes, and they're what stops every build turning out the same. Don't open a pattern file until step 1d.

### 1a. Facts
- **The one job** (sell, apply, book, call, read) and the one number that would show it worked.
- **Who arrives, from where, on what.** Paid traffic on a phone needs speed and the action above the fold. A portfolio visitor on a laptop can take a signature moment.
- **What already exists:** brand colours, logo, fonts, photos, a live site, real figures. Keep what's real and working. A good existing site gets triaged (ui-polish "Triage first"), never redesigned for the sake of it.
- **Constraints:** legal text, pay transparency, accessibility duty, speed budget, who has to sign it off.
- **Unknowns.** If one blocks the design (no photos, no pay, no product), ask up to three questions in one message. Otherwise state the assumption and carry on.

### 1b. Name the defaults
Write what an AI would make for this brief, one line per axis: page shape, hero, ground, type pair, accent use, signature effect, section list, opening line. These are **banned** unless a fact from 1a demands one, and then you name the fact. The tells in ui-polish §1 are banned whatever the brief says.

### 1c. Collect the world
List 6 to 10 concrete things from the subject's real world that a visitor would recognise: materials, objects, signage, tools, documents, places, light, how customers talk. Take them from the brief, the existing site and the client's photos, or ask. Moods like "luxury" or "modern" don't count.

Every major choice has to trace back to one item:
- **Ground:** the colour of their wall, night, water, workwear or product.
- **Type:** the lettering in their world, such as van livery, a menu board, packaging or a timetable.
- **Layout shape:** how their visitors move through the real thing.
- **Signature:** one detail only they'd have.
- **Motion:** how things move in their world: heavy, quick, drifting, mechanical.

### 1d. Two directions, different in kind
Name each in three plain words. For each, give:
- the world item it's built on
- the page shape ([`layouts.md`](layouts.md))
- the hero ([`catalogue.md`](catalogue.md))
- the type pair ([`type.md`](type.md))
- the ground ([`grounds.md`](grounds.md))
- the signature
- the motion budget

The two must differ on at least four of these; a colour swap doesn't make a second direction. Say which defaults from 1b each one beats. Use the library ids so the history can compare them.

### 1e. Check the history
Run `python scripts/history.py check` with both directions' ids (see the script's help). A direction that shares more than two axes with any of the last five builds gets redone on those axes. Then do the mirror test: would a different client in the same category get this exact combination? If so, change the axis that gives it away.

### 1f. Critique, then pick
Score both directions 1 to 5 on:
- **Fit to the job**
- **Specificity:** could it only belong to this client?
- **Hierarchy:** one thing first
- **Restraint:** one signature
- **Build risk:** can it be built well in the time?
- **Speed and access for this audience**

Pick the higher score; on a tie, pick the more specific one. Write one sentence on why, using a fact from 1a. On new builds, show the user the facts, the two directions and your pick, then wait.

### 1g. After the build
Record the build with `python scripts/history.py add ...`, then run the fresh-eyes check (ui-review step 4).

If the brief and the existing site disagree (the brief says "bold", the brand is quiet navy), follow the brand and push the brief's idea into one moment. Say so in the plan.

### How a good designer works, beyond the rules
- **Write the real content first**: the headline, the proof, the price. Then design the container around it. Lorem ipsum hides the hard decisions.
- **Keep a cut list.** What you chose to leave out is part of the design, so write it in the plan.
- **One big contrast of scale per screen:** something very large next to something very small. Even sizes look templated.
- **Design the worst case first:** the phone, the longest title, no photo, one result.
- **Every element answers "who needs this, and when?"** If nobody can say, it goes.
- **Make one thing better than it needs to be** and keep everything else quiet.
- **Borrow structure from life, not from other websites:** how a paver quotes, how a gym logs a set.
- **Leave one visible decision a template never would:** a crop, an alignment, colour in just one place. That's what makes a person feel a person made it.

## 2. Site types

Find the closest row. Hybrids take the stricter motion budget of the two.

| Type | The job | Look that suits | Motion budget | Skills to run | Avoid |
| --- | --- | --- | --- | --- | --- |
| Recruitment / job campaign (paid traffic) | Get an application | Clear, warm, real people from the employer, pay and location in the hero | Minimal: entrance + tactile buttons only | web-design, ui-copy, ui-responsive, ui-speed, **ppc-landing-page, ppc-message-match, ppc-apply-flow** | Preloaders, parallax, anything that delays the form |
| Lead gen / local service (trades, clinics, agencies) | Get a call or quote | Their real work as the subject (photos of jobs done), one strong colour | Low: count-up on proof numbers, before/after slider if it's visual work | web-design, ui-copy, ui-responsive, ui-speed | Stock photos, fake reviews, generic "solutions" copy |
| SaaS / product marketing | Sign up or book a demo | The real product UI, captured, past the frame | Medium: one signature moment (scroll-pinned product, line-draw chart) | web-design, ui-polish, ui-copy, all checks | Gradient blobs, bento grids of vague features, mocked dashboards |
| E-commerce / DTC product | Add to cart | The product huge, material from its world, colour taken from the product | Medium: media switch on hover, liquid transition between variants, overshoot on add to cart | web-design, ui-polish, ui-copy, ui-speed (images!) | Slow hero video, carousels nobody clicks |
| Portfolio / personal / creator | Remember the person, get in touch | Portrait on black or editorial print; one aesthetic, committed | High: preloader allowed (short), text reveal, mask transition into projects | web-design, ui-polish, ui-copy | Template sections (Services, Testimonials, Pricing) for someone with no pricing |
| Brand / campaign / launch | Feel something, share it | One big idea, kinetic type, the campaign colourway applied everywhere | High: one signature effect + supporting ones | web-design, ui-polish, ui-copy, ui-speed | Three effects fighting; effects that hide the message |
| Hospitality / events (restaurant, venue, festival) | Book or buy a ticket | Real photography, date/time/place in the hero | Low-medium: light sweep or reveal on the main image | web-design, ui-copy, ui-responsive | Booking button below the fold, PDF menus |
| Editorial / blog / docs | Read | Type-led, generous measure, quiet surface | Very low | ui-polish (type), ui-copy, ui-accessibility | Animated text you have to wait for |
| Mobile app screen | Complete the task | Bold editorial when it's a product page (big type behind the product, background tinted from it); calm when it's a form | Low: pop-in, tactile press, shape morph on icons | ui-polish, ui-copy, ui-responsive, apple-design for iOS | Flat white default card layouts on hero-type screens |
| Dashboard / internal tool | Answer a question in five seconds | Neutral, dense, one accent for the thing that matters | Low: count-up, line draw on load, nothing on repeat use | **ui-dashboards** instead of web-design, plus polish and checks | Decorative charts, greetings, sparklines on every tile |

## 3. Motion effects by job

Pick effects for what they do, not because they're on a list. One signature effect per page; the rest support it. All off under `prefers-reduced-motion`.

| Job | Effects |
| --- | --- |
| Intro / opening a page | Zoom through, short preloader (only if it hides real load, under ~1.5 s), text reveal with the second line trailing |
| Hide page or data load | Shape transition, typewriter, skeleton with a blurred cross-fade |
| Big headlines | Kinetic typography, mask reveal |
| Stats and proof | Count-up, number pop-in |
| Charts and maps | Line draw |
| Switching products or images | Liquid transition, media switch on hover, flip (saves space) |
| Opening a project or card | Mask transition, shared-element expand |
| Icon swaps | Shape morph, blurred scale swap |
| New messages / notifications | Pop-in, toast slide |
| Depth on a hero | Parallax (small), 3D tilt with glare |
| Premium feel | Overshoot (spring), light sweep across a card |
| Weight and impact | Impact shake (a stamp landing, PAID), burst |
| Feels fast | Motion trail, strong ease-out `cubic-bezier(.22,1,.36,1)` |
| Edgy or youth brands only | Glitch, particles |
| Delight on one action | Confetti, like-button particles, gooey reveal |

## 4. Where to look for material

Open these only when you need inspiration or a component the pattern library doesn't have. Screenshot a reference you like and build towards it; never copy a site wholesale.

- **Supahero** (supahero.io): hero section gallery.
- **MotionSites** (motionsites.ai): interactive site inspiration by section type.
- **21st.dev**: 12,000+ React/Tailwind components, each with a copyable prompt; also has an MCP.
- **Originkit**: animated backgrounds and components.
- **Use & Modify** (usemodify.com): open-source display typefaces with character.
- **Kawaii text animation** (kawaii design): text animation snippets (typewriter, scale-in) with code.
- **React Bits** (reactbits.dev): animated React components, including text effects, 3D card galleries and backgrounds.
- **KokonutUI** (kokonutui.com): ready-made React/Tailwind cards and small interactive pieces.
- **Watermelon UI** (ui.watermelon.sh): free full-page layouts and hero templates. Use them for structure ideas only, because their styling is the generic look this skill avoids.
- **Apache ECharts** (echarts.apache.org): a chart library for when a dashboard needs more than hand-built SVG, such as globes, racing bars, large datasets or zoom and brush. Only for ui-dashboards and data-led pages.
- **Anime.js** (animejs.com): an animation timeline library for sequences too complex for CSS and the Web Animations API. Reach for it only after those, because it adds weight (ui-speed).
- Your own pattern library in this skill folder comes first: it's tested, has no dependencies and follows these rules.
