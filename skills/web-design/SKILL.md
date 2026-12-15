---
name: web-design
description: Art direction for landing pages and marketing websites built with Claude, so they look designed rather than generated. Covers the hero (one huge subject), physical textures instead of flat digital backgrounds, a three-colour palette with a rotated accent, type pairing and image treatment, plus a library of working, animated references for heroes, navigation, section transitions, micro-interactions and footers. Use when designing, building or redesigning a landing page, homepage, portfolio or marketing site, alongside ui-polish for the details and ui-copy for the words.
---

# Web design

A landing page gets a few seconds. It should have one clear subject, a surface that feels like a real material, a palette you can describe in three words, and an ending people remember. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Building a new page:** decide these before writing any code, and write them down in one short block at the top of your plan:
1. The subject (section 1)
2. The material (section 2)
3. The three colours, by name and value (section 3)
4. The signature moment, from the demo library (sections 4 and 5)

Then build, then run `ui-polish` and `ui-copy` over the result.

**Reviewing an existing page:** go through sections 1 to 4 in order, note every miss with file/line and the fix, apply the fixes, and report in the format at the end.

Always respect `prefers-reduced-motion` (the reference footers jump straight to their end state when it is set).

---

## 1. Make the subject huge

- **One subject per hero.** The person, product or object the page is about. Not a collage, not an abstract illustration.
- **Blow it up past the frame.** Let it run off the top, side or bottom of the viewport, or overlap the headline. Cropping says confidence; a small centred product says template.
- **Real material only.** A photo, a cut-out, a render of the actual product. If there's no asset yet, leave a clearly labelled placeholder and ask for one. Don't fill the gap with a blob, a gradient orb or stock imagery.
- **The headline works with the subject, not around it.** Short (one to five words), set large, and placed so the two read as one composition.
- **Check the crop at every width.** On mobile the subject often needs a different crop (`object-position`, art-directed `<picture>` sources), not just a smaller copy.

## 2. Physical textures over digital backgrounds

- **Avoid solid fills and smooth gradients as the main surface.** They read as default and digital.
- **Use a material:** paper, card, concrete, plaster, linen, frosted glass, brushed metal, wood. Pick the one that belongs to the subject's world (a bakery is flour and paper, a gym is rubber and concrete).
- **How to get it:** a real photographed texture (compressed, tiled or large enough not to repeat visibly), or an SVG `feTurbulence` noise layer over a tinted base for subtle grain.
- **Keep it quiet behind text.** Lower contrast on the texture wherever copy sits; check text contrast on the busiest part of the texture, not the average.
- **Frosted glass earns its place only over something moving.** Blur that reveals content scrolling underneath (see the footers below) is a moment. Glass cards on a static gradient are the generic look.

## 3. Pick three distinct colours

1. **Start with two:** one neutral and one coloured. One is dark, one is light. These are the background and the type. Either way round works (dark ink on a pale field, or pale type on a dark coloured field).
2. **The third is the accent.** Take the coloured one and turn at least 120° on the colour wheel (anywhere from 120° to the opposite side). In OKLCH that means changing only the hue angle, then adjusting lightness and chroma so it's vivid against the background.
3. **Use the accent sparingly:** on the subject, on one highlighted word, or on the primary button. Pick one or two of those, not all three, and never on body text or decoration.

Worked example:
- Neutral, light: paper `oklch(0.95 0.015 85)`
- Coloured, dark: navy `oklch(0.28 0.07 255)`
- Accent: navy's hue 255 + 150 = 405, which is 45 on the wheel. That gives copper, `oklch(0.68 0.15 45)`

Checks:
- **Name every colour with a plain word** (Paper, Navy, Copper). If you can't name it, it's probably muddy.
- **Body text hits 4.5:1 contrast** against the background, large text 3:1. The accent on its own rarely needs to carry text.
- **Squint test:** blur your eyes at the page. The accent should be the first thing you see, and only in one or two places.
- **Every other colour is a shade of these three.** Tints of the neutral for surfaces, the coloured one at lower opacity for borders. No fourth hue.

## 4. Give the page an ending: the footer

Most sites end with a grey block of links. The footer is the last thing people see, so make it the signature moment. Pick **one** of these and keep the real links (navigation, contact, legal) readable inside it.

**Start from the working file, not from memory.** Each pattern has a complete, tested reference in [`footers/`](footers/) next to this skill: one self-contained HTML file, no libraries. Read the matching file, copy its structure and its script, then swap in the project's content, colours and type. Don't rebuild an effect from the description below; that's how you get a flat version that doesn't move.

| Pattern | What happens | Reference |
| --- | --- | --- |
| **Frosted glass** | The closing call to action stays pinned and shrinks as you scroll, then the footer slides up over it with a frosted blur. | [`footers/frosted-glass.html`](footers/frosted-glass.html) |
| **Background reveal** | A photo fades in and zooms out behind the last line, the text turns white with it, then the footer rises over the top. | [`footers/background-reveal.html`](footers/background-reveal.html) |
| **Stretching letters** | Each letter of a huge wordmark stretches downward to its own length, on a spring, so it overshoots and settles. | [`footers/stretching-letters.html`](footers/stretching-letters.html) |
| **Parallax reveal** | The footer is fixed underneath the page and comes out from under the last image, moving slower than the page, in a colour sampled from that image. | [`footers/parallax-reveal.html`](footers/parallax-reveal.html) |
| **Blurred logo** | A huge logo rises into place half behind the footer; the footer's backdrop blur frosts the half it covers. | [`footers/blurred-logo.html`](footers/blurred-logo.html) |
| **Staircase** | Bars slide in from alternate sides and lock into a staircase that leads into the footer, and again at the very bottom. | [`footers/staircase.html`](footers/staircase.html) |
| **Hover letters** | Each letter of the wordmark opens into a photo under the cursor. | [`footers/hover-letters.html`](footers/hover-letters.html) |

**What makes it move like the real thing.** The flat versions all make the same mistakes. Avoid them:
- **Tie the effect to scroll position continuously.** It should track the scrollbar frame by frame, not fire once when the footer enters the screen.
- **Smooth the value, don't apply it raw.** Ease towards the scroll position each frame (`shown += (target - shown) * 0.1`), or use a small spring for anything that should feel physical (`v = (v + (target - x) * k) * 0.8; x += v`). Raw scroll values look jittery and mechanical.
- **Give each element its own timing.** Letters, bars or layers that move in lockstep read as one flat shape. Vary the stretch, stiffness or delay per element.
- **Move more than one property.** Scale plus position, opacity plus zoom, colour plus blur. One property on its own looks like a slider.
- **Pin what should stay put.** Use `position: sticky` inside a tall wrapper (around 200 to 250svh) so there's scroll distance for the effect to play out.
- **Make it big enough to notice.** Wordmarks at 20 to 35vw, stretches of 1.5 to 3 times, blurs of 24 to 30px. Subtle versions of these patterns just look broken.

Rules for all of them:
- **One signature moment per page.** Two big effects cancel out. Navigation, section transitions and micro-interactions (section 5) support it and stay quieter.
- **Performance:** `backdrop-filter` and large blurs are expensive. Keep the blurred area small, avoid stacking blurs, and test on a mid-range phone.
- **Reduced motion:** show the end state with no movement.
- **The footer still works as a footer.** Links readable, tappable (44px targets), and in a sensible order with keyboard focus visible.

## 5. The rest of the page: the demo library

Footers are one shelf of a bigger library. Every folder below sits next to this skill and holds working, single-file references built to the same standard, plus an `index.html` listing them. The same rule applies: **read the reference, copy its structure and script, then adapt.** Pick at most one hero effect, and keep the others in a supporting role.

| Folder | Use it for | What's in it |
| --- | --- | --- |
| [`heroes/`](heroes/) | The first screen: the subject and the headline | A subject that breaks the frame and tilts with the cursor, kinetic type, a product pinned while features scroll past, a photo that zooms out into the layout, a split hero moving in opposite directions |
| [`navigation/`](navigation/) | Getting around without the nav taking over | A bar that hides on scroll down and returns on scroll up, a fullscreen menu with a circular reveal, an indicator that glides between items, a full-width bar that morphs into a floating pill |
| [`sections/`](sections/) | Moving between sections so the page flows | Background colour that blends between sections, a pinned sideways-scrolling row, cards that stack, a statement that fills in as you read, numbers that count up with a chart that draws in |
| [`interactions/`](interactions/) | Small moments that make it feel expensive | A magnetic button, save with loading and a drawn tick, a card that expands into its detail view, a counting preloader with a curtain wipe, popovers and stacking toasts |
| [`footers/`](footers/) | The ending (section 4) | Seven footers |

Choosing:
- **Marketing site or portfolio:** one hero effect, a quiet nav (hide-on-scroll or morphing pill), one or two section transitions, and one footer. That's plenty.
- **Landing page with one job:** a strong static hero with the subject huge, a magnetic or simply large CTA, no preloader, no fullscreen menu. Speed matters more than spectacle here.
- **Product or app:** the interactions folder is the one that matters. Save, expand, popover and toast are what people touch every day, so keep them fast (ui-polish section 2, frequency of use).
- **Never a preloader** on a page that loads in under a second. It's a delay dressed up as an effect.

## 6. Type and images

The fastest way to look generated is the default font and a stock photo.

**Type.** One display face and one text face, chosen for the subject, with a clear contrast between them (serif and sans, or condensed and wide). Some pairings that work, all free on Google Fonts:

| Display | Text | Feels |
| --- | --- | --- |
| Newsreader | Hanken Grotesk | Editorial, calm, considered |
| Anton | Hanken Grotesk | Loud, poster, confident |
| Bricolage Grotesque | Newsreader | Characterful, a bit playful |
| Libre Caslon Text | Work Sans | Traditional, trustworthy |
| IBM Plex Serif | IBM Plex Sans (+ Plex Mono) | Technical, precise; good for dashboards |

- **Avoid as defaults:** Inter, Space Grotesk, Poppins and Montserrat for display. They're fine faces; they're also what every generated page uses.
- **Load only the weights you use**, and set a type scale of five to seven sizes with clear jumps between them.
- **Display sizes are big:** hero headlines between 64 and 140 px on desktop with tight line-height (0.9 to 1.05) and slight negative letter-spacing.

**Images.** One treatment across the whole page, so photos from different sources look like they belong together:
- **Real over stock:** the actual product, the actual team, the actual place. Handshakes, people pointing at laptops and generic offices are worse than no photo.
- **No AI-generated people** standing in for real customers, staff or candidates. People notice, and it reads as a lie.
- **Pick one treatment:** a consistent crop and light, a duotone in the page's colours, a grain overlay, or cut-outs on the page colour. Apply it to every image.
- **Image colour belongs to the palette.** Sample the footer or section colour from the photo next to it (the parallax footer does this), or grade the photos towards the palette.

---

## Review output format

```
## Web design review: <page>

### Plan
- Subject: <what, how it's cropped>
- Material: <texture>
- Colours: <Neutral (value)>, <Colour (value)>, <Accent (value), used on>
- Signature moment: <footer pattern or hero interaction>

### Fixed
- [Subject] Product scaled from 40% to 120% of hero height, cropped off right edge (Hero.tsx:24)
- [Colour] Removed fourth hue (teal) from cards, now Navy at 8% (globals.css:31)

### Left as is (with reason)
- No textured background on pricing: dense tables need a flat surface.

### Worth considering
- One or two bigger changes that need the owner's call.
```
