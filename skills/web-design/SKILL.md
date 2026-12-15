---
name: web-design
description: Art direction for landing pages and marketing websites built with Claude, so they look designed rather than generated. Covers the hero (one huge subject), physical textures instead of flat digital backgrounds, a three-colour palette with a rotated accent, and footers that end the page with a memorable scroll or hover moment. Use when designing, building or redesigning a landing page, homepage, portfolio or marketing site, alongside ui-polish for the details and ui-copy for the words.
---

# Web design

A landing page gets a few seconds. It should have one clear subject, a surface that feels like a real material, a palette you can describe in three words, and an ending people remember. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Building a new page:** decide these before writing any code, and write them down in one short block at the top of your plan:
1. The subject (section 1)
2. The material (section 2)
3. The three colours, by name and value (section 3)
4. The signature moment: which footer pattern, or one hero interaction (section 4)

Then build, then run `ui-polish` and `ui-copy` over the result.

**Reviewing an existing page:** go through sections 1 to 4 in order, note every miss with file/line and the fix, apply the fixes, and report in the format at the end.

Always respect `prefers-reduced-motion`, and make sure every effect has a plain fallback where the browser doesn't support it.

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

Most sites end with a grey block of links. The footer is the last thing people see, so make it the signature moment. Pick **one** of these, keep the real links (navigation, contact, legal) readable inside it, and build it with CSS scroll-driven animations (`animation-timeline: scroll()` / `view()`) where you can, wrapped in `@supports` with a static fallback.

| Pattern | What happens | How to build it |
| --- | --- | --- |
| **Frosted-glass footer** | The closing CTA shrinks as you scroll, then the footer slides up over it with a frosted blur. | CTA is `position: sticky` and scales down on a view timeline; the footer sits above it in z-order with `backdrop-filter: blur(24px) saturate(1.4)` and a translucent fill. |
| **Background reveal** | A photo fades in behind the last section, the text turns white, then the footer rises over it. | Photo layer's opacity and the text colour are driven by the same view timeline; footer follows in normal flow. |
| **Stretching letters** | As the footer comes in, each letter of the big wordmark stretches downward by a different amount. | Split the wordmark into `<span>`s, give each a `--stretch` value, animate `scaleY` from 1 to `var(--stretch)` with `transform-origin: top` on a view timeline. Keep the full word in an `aria-label`. |
| **Parallax reveal** | The footer slides out from under the section above, moving slightly slower than the page, in a colour taken from that section's image. | Footer is `position: sticky; bottom: 0` (or fixed) under a main column with a higher z-index and a solid background; a small `translateY` on a scroll timeline adds the parallax. Sample the colour from the image, don't guess it. |
| **Blurred logo** | A huge logo sits half behind the footer; the footer blurs the half it covers. | Oversized wordmark positioned to straddle the footer's top edge; the footer gets `backdrop-filter: blur()`. Works best when the logo is the accent colour. |
| **Staircase** | Blocks slide in from both sides as you scroll and lock together into steps, top and bottom. | A stack of full-width bars, alternating `translateX(-100%)` / `translateX(100%)` to 0, staggered across one view timeline. |
| **Hover-image letters** | Each letter of the wordmark turns into a photo when you hover over it. | One `<span>` per letter with its own image; on `:hover` swap to `background-clip: text` with the photo, or fade a clipped image in over the glyph. Pointer devices only (`@media (hover: hover)`); touch gets the static wordmark. |

Rules for all of them:
- **One effect per page.** Two signature moments cancel out.
- **Performance:** `backdrop-filter` and large blurs are expensive. Keep the blurred area small, avoid stacking blurs, and test on a mid-range phone.
- **Reduced motion:** show the end state with no movement.
- **The footer still works as a footer.** Links readable, tappable (44px targets), and in a sensible order with keyboard focus visible.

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
