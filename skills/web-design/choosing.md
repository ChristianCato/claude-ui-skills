# Choosing: brief → site type → skills, look and motion

Read this once at the start of a build or review, before any other reference file. It decides which skills run and which pattern files are worth opening, so the rest stays unread.

## 1. Read the situation (two minutes, then commit)

Answer these four in the plan, one line each:

1. **What is it, and what's the one job?** (sell a product, get an application, book a table, show a portfolio, answer a question on a dashboard)
2. **Who arrives, from where, on what?** Paid traffic on a phone needs speed and one action above the fold. Someone browsing a portfolio on a laptop can take a signature moment.
3. **What already exists?** Brand colours, logo, fonts, photos, a live site. Keep what's real and working. A good existing site gets triaged (ui-polish "Triage first"), never redesigned for the sake of it.
4. **What would a great site of this type do that a generic one wouldn't?** Name it. That becomes the Signature.

If the brief and the existing site disagree (the brief says "bold", the brand is quiet navy), follow the brand and push the brief's idea into one moment. Say so in the plan.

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
- Your own pattern library in this skill folder comes first: it's tested.
