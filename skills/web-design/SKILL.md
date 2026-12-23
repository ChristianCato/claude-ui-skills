---
name: web-design
description: Art direction for landing pages and marketing websites built with Claude, so they look designed rather than generated. Covers the hero (one huge subject), physical textures instead of flat digital backgrounds, a three-colour palette with a rotated accent, type pairing and image treatment, plus a library of working, animated references for heroes, navigation, section transitions, micro-interactions and footers. Use when designing, building or redesigning a landing page, homepage, portfolio or marketing site, alongside ui-polish for the details and ui-copy for the words.
---

# Web design

A landing page gets a few seconds. It should have one clear subject, a surface that feels like a real material, a palette you can describe in three words, and an ending people remember. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Start with [`choosing.md`](choosing.md).** Its section 1 is the brief: facts, the defaults to ban, the subject's world, two directions different in kind, a history check and a critique. The rest gives the site type, the skills to run, a motion budget and the effects that fit. The libraries it points to ([`layouts.md`](layouts.md), [`type.md`](type.md), [`grounds.md`](grounds.md), [`catalogue.md`](catalogue.md)) are opened only at brief step 1d.

**Write a direction before the plan block:** Product; Character (two or three concrete words, with "clean", "modern", "sleek", "minimal" and "premium" banned); World (the place or material that tints the neutrals); Moments (one or two places colour lives); Signature (one small detail only this product would have). Show it and wait for a reply on new builds.

**Building a new page:** decide these before writing any code, and write them down in one short block at the top of your plan:
0. One aesthetic, named in a few words (e.g. "editorial print", "cinematic portrait on black", "swiss grid"). Left alone, AI averages several styles into none. Every later choice has to fit this one.
1. The subject (section 1)
2. The material (section 2)
3. The three colours, by name and value (section 3)
4. The patterns for each slot (hero, navigation, sections, interactions, footer), chosen with the scoring in section 5, with the score table in the plan

Then test the top two for the hero and the signature moment side by side (section 5, step 4), build the winner, and run `ui-polish` and `ui-copy` over the result.

**Reviewing an existing page:** go through sections 1 to 4 in order, note every miss with file/line and the fix, apply the fixes, and report in the format at the end.

Always respect `prefers-reduced-motion` (the reference footers jump straight to their end state when it is set).

---

## 1. Make the subject huge

- **One subject per hero.** The person, product or object the page is about. Not a collage, not an abstract illustration.
- **Blow it up past the frame.** Let it run off the top, side or bottom of the viewport, or overlap the headline. Cropping says confidence; a small centred product says template.
- **Real material only.** A photo, a cut-out, a render of the actual product. If there's no asset yet, leave a clearly labelled placeholder and ask for one. Don't fill the gap with a blob, a gradient orb or stock imagery.
- **The headline works with the subject, not around it.** Short (one to five words), set large, and placed so the two read as one composition.
- **Portrait hero recipe (personal sites, founders, creators):** a full-height photo of the person on pure black (`#000`, no gradient), with the name or headline set huge *behind* the head. Stack it as background → title → cut-out photo (transparent PNG or `mask-image`) so the head overlaps the letters. A soft glow behind the title (`text-shadow` or a blurred copy at low opacity) separates it from the black.
- **App product screens, same idea:** the product huge, the name set enormous behind it, the background tinted from the product's own colour. A flat white card with a small product photo is the default to beat.
- **Short preloader and media switch** suit portfolios and brand sites: a preloader only if it hides real load (under ~1.5 s), and hovering thumbnails swaps the hero image. Never on paid-traffic pages.
- **Check the crop at every width.** On mobile the subject often needs a different crop (`object-position`, art-directed `<picture>` sources), not just a smaller copy.
- **Fold check at 1280×800:** headline, the sentence under it, the primary action and the visual's focal point all show without scrolling. No dead empty band; the product view can start low and run off the bottom to invite a scroll. Fill spare height with a bigger visual or type, never more copy.
- **If the product exists, screenshot it** in a telling state rather than building a styled-div mock. Never draw fake browser chrome (traffic lights, URL pill); one device frame at most; check captures for personal data.
- **Log in is a quiet text link** beside the one nav button, not a second button.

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

**Start from the working file, not from memory.** Each of the seven footers has a complete, tested reference in [`footers/`](footers/) next to this skill: one self-contained HTML file, no libraries. Choose one with the scoring in section 5 (their needs and fit are in [`catalogue.md`](catalogue.md)), then read that file, copy its structure and its script, and swap in the project's content, colours and type. Don't rebuild an effect from a description; that's how you get a flat version that doesn't move.

**What makes it move like the real thing.** The flat versions all make the same mistakes. Avoid them:
- **Tie the effect to scroll position continuously.** It should track the scrollbar frame by frame, not fire once when the footer enters the screen.
- **Smooth the value, don't apply it raw.** Ease towards the scroll position each frame (`shown += (target - shown) * 0.1`), or use a small spring for anything that should feel physical (`v = (v + (target - x) * k) * 0.8; x += v`). Raw scroll values look jittery and mechanical.
- **Give each element its own timing.** Letters, bars or layers that move in lockstep read as one flat shape. Vary the stretch, stiffness or delay per element.
- **Move more than one property.** Scale plus position, opacity plus zoom, colour plus blur. One property on its own looks like a slider.
- **Pin what should stay put.** Use `position: sticky` inside a tall wrapper (around 200 to 250svh) so there's scroll distance for the effect to play out.
- **Make it big enough to notice.** Wordmarks at 20 to 35vw, stretches of 1.5 to 3 times, blurs of 24 to 30px. Subtle versions of these patterns just look broken.

Rules for all of them:
- **One signature moment per page.** Two big effects cancel out. The other slots (section 5) support it and stay quieter.
- **Performance:** `backdrop-filter` and large blurs are expensive. Keep the blurred area small, avoid stacking blurs, and test on a mid-range phone.
- **Reduced motion:** show the end state with no movement.
- **The footer still works as a footer.** Links readable, tappable (44px targets), and in a sensible order with keyboard focus visible.

## 5. Choosing patterns: inventory, score, test

The library has 34 working patterns in five folders next to this skill: [`heroes/`](heroes/), [`navigation/`](navigation/), [`sections/`](sections/), [`interactions/`](interactions/) and [`footers/`](footers/). [`catalogue.md`](catalogue.md) says what each one needs, what it suits and when to avoid it. **Read the catalogue before choosing anything.**

**Why this section exists:** left alone, Claude picks the first pattern it reads on every shelf, every time, so every site ends up with the same hero, nav and footer. The order of a list is not a recommendation. The steps below make the choice come from the project instead.

### Step 1: take an inventory of the project

Before looking at any pattern, write down in the plan:
- **Assets:** what imagery and content actually exists. One product photo? A cut-out? One great landscape? Twenty project photos? None? Real numbers? A sequence of steps? A strong one-paragraph statement? If you don't know, ask; don't assume photos exist.
- **Personality:** two words from *calm, bold, playful, premium, technical, warm, editorial*.
- **Goal:** the one thing the page must get people to do.
- **Audience and device:** mostly phone or mostly desktop? Paid traffic (speed matters most) or people who chose to visit?
- **Name length:** the brand or wordmark, since several patterns depend on it.

### Step 2: score every pattern in each slot

For each slot (hero, navigation, section transitions, interactions, footer), go through **every** pattern in that slot's catalogue table, not just the first few, and score it:

| Criterion | Points | How to judge |
| --- | --- | --- |
| **Needs met** | gate, then 0 to 3 | If the project lacks what "Needs" asks for, the pattern is out: score 0 and stop. Otherwise 3 if the content is strong, 2 if adequate, 1 if you'd have to stretch it |
| **Personality fit** | 0 to 3 | How well "Suits" matches the two personality words |
| **Goal fit** | 0 to 2 | Does the effect help the page's one job, or just decorate? |
| **Device and speed fit** | 0 to 2 | Check "Avoid when" and "Cost" against the audience: hover-only patterns on phone traffic, heavy blur on paid landing pages, and so on |
| **Freshness** | −1 to 0 | −1 if you used it on one of the last three projects you know about (see the history file below), unless it scores clearly higher than anything else |

Write the table into the plan with a one-line reason for each score, including for the patterns you reject. The highest total wins the slot. On a tie, choose the one that uses content this project has and others wouldn't.

Section transitions are optional: use zero, one or two, and only where a section's content matches the pattern's "Needs" (numbers for `count-up`, a sequence for `horizontal-scroll`). Micro-interactions follow the page's real actions; don't add one that has no job.

**Sanity check before moving on:** if your picks across the slots are all the patterns you'd have picked without the scoring, or the same set as your last project, re-read the inventory. A coffee roaster, an accountancy firm and a music festival should not end up with the same five patterns.

### Step 3: keep a history

Run `python scripts/history.py check` with the ids for every axis (page shape, hero, ground, type, accent, signature, motion, nav, footer) before committing to a plan. It flags any build in the last five that shares more than two axes, and any id used in three of the last ten builds. After the build, run `python scripts/history.py add --project "<name>"` with the same ids. The history lives in `~/.claude/web-design-history.jsonl` and covers every project, so the same picks can't follow you from client to client. If the file can't be written (a cloud or sandboxed session), say so and keep the ids in the plan instead.

### Step 4: test the top two

For the **hero** and for the **signature moment** (usually the footer), don't trust the scores alone. Build the top two candidates with the project's real content, colours and type, and compare them:

1. Make each one a standalone page, for example `variants/hero-a.html` and `variants/hero-b.html`, from the reference files.
2. Serve the folder (`npx serve .` or `python -m http.server`) and open [`compare.html`](compare.html) from this skill, copied into the project, with both pages: `compare.html?a=variants/hero-a.html&b=variants/hero-b.html`. It shows them side by side with scrolling synced, at desktop or phone width.
3. Scroll through both at 1440 px and at 390 px, and take screenshots at the start, middle and end of each effect if a browser tool is available.
4. Judge them on five questions:
   - Is the subject or message clear in the first second, at both widths?
   - Is every line of copy readable at every scroll position?
   - Does the effect say something about this brand, or would it fit any site?
   - Does it run smoothly? (No visible stutter; in Chrome's Performance panel, no long frames during the effect.)
   - Does it still work with reduced motion turned on?
5. Show the user both, with screenshots and your recommendation and the reason, and let them choose unless they've told you to decide. Then delete the losing variant and build the page around the winner.

Skip the test only for small pages, or when one pattern scored at least 3 points clear of the next.

### Combining patterns

- **One signature moment per page.** Decide which slot carries it: usually the one where the project's strongest asset lives (the great photo, the punchy wordmark, the real numbers). Every other slot still gets its best-scoring pattern, built quieter: roughly half the movement and duration of the reference, no pinning, and no second use of the hero's photo. If the hero and footer both want the same single image, give the footer a different crop or the next-best pattern that doesn't need it.
- **Landing pages with one job:** a strong hero, a large call to action, no preloader, no fullscreen menu. Speed matters more than spectacle.
- **Products and apps:** the interactions matter most, because they're what people touch every day. Keep them fast (ui-polish section 2, frequency of use).
- **Never a preloader** on a page that loads in under a second. It's a delay dressed up as an effect.
- **Copy the reference, then adapt.** Read the chosen pattern's HTML file, keep its structure and script, and replace the content, colours and type. Don't rebuild it from a description.
- **Every section below the hero needs mass:** its widest row spans 10+ of 12 columns and holds a visual 360px+ tall, three or four items across, a list of three or more rows, or a statement at heading size. A heading plus a paragraph isn't a section. No more than two neighbouring sections with the same skeleton; follow a dense section with a quiet one.
- **End on the visitor's job** (the booking, the buy box, the next date), not a stock email sign-up. A figures row only for numbers the user actually gave; a steps section only for a real process.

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

- **Avoid as defaults:** Inter, Space Grotesk, Poppins and Montserrat for display, and the DM Sans + DM Serif pairing Claude reaches for when told to avoid Inter. They're fine faces; they're also what every generated page uses.
- **Load only the weights you use**, and set a type scale of five to seven sizes with clear jumps between them.
- **Display sizes are big:** hero headlines between 64 and 140 px on desktop with tight line-height (0.9 to 1.05) and slight negative letter-spacing.

**Images.** One treatment across the whole page, so photos from different sources look like they belong together:
- **Real over stock:** the actual product, the actual team, the actual place. Handshakes, people pointing at laptops and generic offices are worse than no photo.
- **No AI-generated people** standing in for real customers, staff or candidates. People notice, and it reads as a lie.
- **Pick one treatment:** a consistent crop and light, a duotone in the page's colours, a grain overlay, or cut-outs on the page colour. Apply it to every image.
- **Image colour belongs to the palette.** Sample the footer or section colour from the photo next to it (the parallax footer does this), or grade the photos towards the palette.

---
- **Scale:** h2 at least 40px at 1440 (~52 default), hero ~1.5× the h2, h2 ~2× item titles. Section gaps 120px+ and varied (120, 144, 176), never one uniform gap.
- **Photos below the hero take at most a third of the page**, and two photo-led sections never touch. Text over a photo sits on its calmest part with a one-sided scrim and reaches 4.5:1. Frame photos with an inset 1px outline at 6–10% ink (`outline-offset: -1px`), not border plus shadow.
- **Generated images:** prompt with one-sentence subject, simple setting, light and palette naming the page background hex, one style, calm space where text will sit, and exclusions (no text, logos, UI, watermark). Ask at 2× display size. Never ask for grain (it bakes in artefacts); blend edges into the page with `mask-image: radial-gradient(closest-side, #000 70%, transparent)`.

## Review output format

```
## Web design review: <page>

### Plan
- Subject: <what, how it's cropped>
- Material: <texture>
- Colours: <Neutral (value)>, <Colour (value)>, <Accent (value), used on>
- Patterns: hero <pattern> (9, beat <runner-up> 7 in the side-by-side test), nav <pattern>, sections <patterns or none>, footer <pattern>
- Rejected: <pattern>, no strong photo; <pattern>, mostly phone traffic

### Fixed
- [Subject] Product scaled from 40% to 120% of hero height, cropped off right edge (Hero.tsx:24)
- [Colour] Removed fourth hue (teal) from cards, now Navy at 8% (globals.css:31)

### Left as is (with reason)
- No textured background on pricing: dense tables need a flat surface.

### Worth considering
- One or two bigger changes that need the owner's call.
```

---
Some rules adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0, changes made) and [Hallmark](https://github.com/Nutlope/hallmark) by Nutlope (MIT).
