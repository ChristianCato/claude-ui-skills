---
name: ui-polish
description: Review and improve any website, app, dashboard or UI built with Claude from a human, visual-design standpoint, then apply the fixes. Covers motion, interaction laws, colour, typography, spacing, layout, copy and "AI-generated look" tells. Use when asked to review, polish, critique, refine or "make it feel premium/human" for any front-end, or as baseline design rules when building a new page or component.
---

# UI polish

Make the interface feel designed by a person who cares, not generated. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Reviewing an existing page or app:**
1. Read the code (and screenshot it if a browser is available) before changing anything.
2. Go through the checklist sections below in order. Note every violation with the file/line and the fix.
3. Apply the fixes. Prefer CSS over JS, native features over libraries.
4. Report back in a short list grouped by section: what changed and why, in one line each. Flag anything you deliberately left alone.

**Triage first.** Heavy slop gets the full pass. Light slop gets polish only: keep the brand, palette, type and layout, and put bigger ideas under "Worth considering". A good screen gets two or three small suggestions with exact values, applied only if the user agrees. Never change a good screen just to make it different.

**Building something new:** treat every section as the baseline spec. Apply it from the first line of CSS.

Always respect `prefers-reduced-motion`: wrap non-essential animation in `@media (prefers-reduced-motion: no-preference)` or tone it down to opacity-only.

---

## 1. Remove the AI tells (do this first)

- **Eyebrows:** delete the small line above a heading and reread. If no fact, destination or identifier was lost, it stays deleted. Open sections with nothing, a heading that starts with the subject, or a change of background instead.
- **Borders around everything** make the page feel boxed in. Remove unnecessary hairlines; use spacing and surface colour to group instead.
- **Pulsing green "live" dots:** remove them unless something is genuinely live.
- **Generic glow** (blurred coloured blob behind a card or hero): remove it. Don't swap one trend for another (glass, grain, neon, bento).
- **Light with no source:** if something glows, the light must come from somewhere on the page (a lamp, a screen, the product's headlights, one neon tube) and fall on what's near it, such as a reflection on the floor or a lit edge. A glow that comes from nothing is the tell; one motivated light is a look.
- **Gradients only as a small tone shift inside one neutral** (e.g. `#2b2b2b` to `#1f1f1f` on an active row), never hue to hue. Purple-to-blue, purple-to-pink and cyan-on-dark (gradient text included) are stock tells, as are a framework's default swatches used as-is (Tailwind indigo-500, violet-600, slate-900). Texture comes from the page's chosen material (web-design §2), not a grain overlay patched on.
- **Nothing stands out:** fix the visual hierarchy. One clear focal point per view, and enlarge the primary CTA.
- **Cramped:** open up leading and spacing so components breathe.
- **Three identical cards with emoji icons:** let the content set the layout (four items, four columns) and give card styling only to the thing that has to stand out.
- **Same radius, shadow and fade-up on every block:** vary them by importance. If everything is a card that slides in, nothing is.
- **Default font and everything centred:** pick type that suits the subject and left-align by default. Swapping the font alone won't fix a page with no other decisions in it.
- **The "less AI" defaults are tells too:** warm cream with a serif and terracotta accent, or near-black with one acid-green highlight.
- **Decoration instead of substance:** replace stock illustrations, abstract blobs and numbered markers (01 / 02 / 03) on things that aren't a sequence with real material from the subject: actual screens, real names, real units, real numbers.
- **Hype badges:** `PRO`, `New ✨`, `Beta 🚀`, and the pill above the hero (`✨ Introducing X 2.0`) go. If the news is real, one quiet text link.
- **Shouty small text:** labels, captions, table heads, tags and nav links at 15px or under are never uppercase or letter-spaced past 0.03em. Body face, one step smaller, sentence case. Monospace only for code and measurements, never as a "technical" costume.
- **Template punctuation:** meta joined with middle dots (`A · B · C`), `Learn more →` arrows glued to link text, decorative dots before labels, `WORD - fragment` labels.
- **Fake material:** an SVG/CSS drawing of an object bigger than an icon, a gradient box where a picture should be, or 24+ identical dots standing for a quantity. Set the number in type or use a real image.
- **Swap test before handing over:** put a competitor's name in. If the screen still fits, push the copy, the visual and one signature detail harder.

## 2. Interaction laws

- **Fitts's law:** big and close beats tiny and far. Primary actions should be large and near where the user's attention already is.
- **Hick's law:** every extra choice slows people down. Cut the menu. Remove or collapse options that aren't needed.
- **Doherty threshold:** respond in under 400 ms or it feels broken. Give instant feedback (optimistic UI, pressed state, skeleton) even when the real work takes longer.
- **Frequency of use:** the more often something is used, the less it should animate. Daily actions should be near-instant; rare moments can be expressive.
- **Keep Delete far away from Save.** Destructive actions are visually separated and secondary in style.

## 3. Motion

### Feedback and transitions
- **Pulse to confirm success.** Don't just say "saved", make them feel it (a brief scale pulse, check mark draw, colour flash).
- **Expand the same element, don't swap it out.** Grow the card/button into the next state so the eye never loses it (shared-element / FLIP / View Transitions API).
- **Crossfade icons with a blur.** A hard swap looks like a glitch; a blur (e.g. `filter: blur(4px)` + opacity + slight scale during the swap) looks like a morph.
- **Rubber band past the edge.** A hard stop feels broken; resistance feels real (overscroll, drag limits, sliders).
- **Reveal with masks.** Fades are fine, but a wipe (`clip-path` or `mask-image` animation) makes it a real entrance.
- **Stage the focus.** If everything's loud, nothing is. Dim the rest when something needs attention (modals, onboarding, active item).

### Timing
- **Stagger list rows ~50 ms apart** and it feels alive.
- **Don't load everything at once.** Stagger page components on entry.
- **Dropdowns/popovers: 150–250 ms.** Slower and the UI feels like it's thinking.
- **Exits are shorter than entrances.** Nobody wants to watch something leave (e.g. enter 200 ms, exit 120–150 ms).
- **Popovers start at scale 0.95, never 0.** Also set `transform-origin` to the trigger.
- **One easing curve for the whole screen**, e.g. `cubic-bezier(0.22, 1, 0.36, 1)`. Hover/press/toggle 120–180 ms, entrances and sheets 300–500 ms, rise 6–12px, stagger at most six items.
- **At most one entrance on load:** the main content fades and rises once. Not every block flying in from a different side.
- **Content is visible with JavaScript off.** Hide reveal elements only under a `.js` class set by script, or use `@starting-style`.
- **Never `transition: all`**, and never animate `width`, `height`, `top`, `left`, `margin` or `padding`. Name the properties; move with `transform` and `opacity`.
- **Focus rings appear instantly.** Tooltips wait 800–1000 ms on hover, 0 ms on keyboard focus.
- **Hover is one small signal on the container.** No `hover:scale` on ordinary cards, no zooming the image inside, nothing on non-interactive elements. (Craft moments like 3D tilt are the deliberate exception, one per page.)
- **Anything that moves for more than 5 seconds** (marquee, loop, video) pauses on hover and focus, stops off screen and under reduced motion, and has a visible pause button.

### Transitions AI skips unless asked
Generated UIs swap states with no motion at all. This is @jonahwest.ai's list of 20 "high craft" transitions; where he names the detail that sells it, it's in quotes. Ask for these by name. Keep each under ~300 ms and turn them all off for `prefers-reduced-motion`.

1. **3D tilt** on cards: rotate a few degrees toward the cursor, "glare under the cursor" (a radial highlight that follows it).
2. **Number pop-in:** digits enter with "soft blur" + rise, not a hard swap.
3. **Text state swaps** (Save → Saving → Saved): crossfade the label in place, width animating.
4. **Confetti burst** on a big action, particles "landing on the button".
5. **Gooey plus reveal:** a + button that blobs/morphs open into its options (SVG goo filter).
6. **Icon swap:** "scale and blur" during the change.
7. **Success check:** enters through a "heavy blur" into sharp.
8. **Avatar group hover:** stacked avatars fan out / lift on hover.
9. **Card stack hover:** cards spread with "spring overshoot".
10. **Error state shake:** a few shakes that decay, "smaller last shake".
11. **Input clear with dissolve:** clearing a field dissolves the text, it doesn't just vanish.
12. **Skeleton loader and reveal:** "blurred cross-fade" from skeleton to content.
13. **Text reveal:** lines stagger in, "second line trailing" the first.
14. **Shimmer text:** a light sweep across text for loading/AI-thinking states.
15. **Organic shimmer:** placeholder shimmer with an uneven "edge glow", not a flat bar.
16. **Dropdown menu morph:** the menu "grows from the button" (transform-origin on the trigger).
17. **Toast open/close:** slides in, others shift, exits faster than it entered.
18. **Like button:** pop + "scattered particles".
19. **Learn more hover:** the chevron becomes an "arrow opening up" (shaft draws in).
20. **Checkbox check:** the tick path draws itself (`stroke-dashoffset`).

Also check the basics generated code forgets: modal/sheet open and close, tab indicator sliding between tabs, accordion height (`grid-template-rows: 0fr → 1fr`), route changes (View Transitions API).

### Character (use with restraint)
- **Ease in-out for movement.** Linear motion is how you spot a beginner. Use ease-out for things entering, ease-in for things leaving.
- **Move in arcs.** Straight lines feel robotic; arcs feel tossed.
- **Squash and stretch.** Let a toggle knob stretch while it travels so it feels physical.
- **Anticipation.** A tiny wind-up before a move makes it feel thrown.
- **Follow-through.** The container moves first; the details catch up a beat later.
- **No bounce on everyday UI.** A delete dialog shouldn't jiggle. Save bounce for moments of delight.

### Expressive extras (landing pages, heroes, dashboards)
- **Animate the headline** (mask reveal, word stagger) to draw emphasis.
- **Animate data** on dashboards: count-up numbers, charts drawing in, so it feels alive.
- **Hero depth:** a subtle 3D parallax tilt that follows the cursor. Keep it small (a few degrees), disable on touch and reduced motion.

## 4. Colour

- **Use OKLCH, not HSL.** HSL lightness isn't perceptual; OKLCH keeps steps even.
- **Gradients in OKLCH** (`linear-gradient(in oklch, …)`) so they stay vivid instead of going grey in the middle.
- **Keep the same hue across every shade** of a colour; vary lightness and chroma only.
- **Don't use pure black or pure grey.** Tint neutrals slightly (a touch of blue works by default, or toward the brand hue).
- **On coloured backgrounds, tint your text** toward that background colour instead of using plain white/black/grey.
- **Alpha borders, not solid hex.** `border-color: oklch(0% 0 0 / 0.1)` blends with whatever is behind it.
- **Dark mode:**
  - Shadows barely show, so express elevation with lighter surfaces.
  - Tone down brand colours (lower chroma/lightness) so they don't vibrate.
- **Product shots on white backgrounds:** `mix-blend-mode: multiply` makes the white disappear on light-tinted surfaces.
- **Same grey, different look:** a grey looks lighter on a dark ground and darker on a light one. Judge colours in place, not in isolation, and re-check contrast on every background a token appears on.
- **Dark mode surfaces lift, they don't darken:** each raised layer (sheet, menu, card) is one step lighter than the one below. A sheet the same colour as the page disappears.
- **Three text roles only:** primary, secondary, muted, all from one tinted neutral ramp. Muted is for meta and captions and stays near 4.5:1.
- **Selected state** is a surface step plus a top hairline (`inset 0 1px 0 rgba(255,255,255,.12)`), not a gradient with a glow.
- **Dark themes:** the primary button can be off-white with dark text, leaving the accent for one small place (selection, a key figure).
- **Theme the browser bits:** `::selection`, `caret-color`, `scrollbar-color`.

## 5. Typography

- **Left-align long paragraphs.** Never centre body copy longer than two or three lines.
- **Body text stays regular weight.** If everything's bold, nothing stands out.
- **Headlines get tighter line-height** than body (e.g. 1.05–1.2 vs 1.5–1.7). Large headlines often want slight negative letter-spacing.
- **Align mixed text sizes on the baseline**, not the centre (`align-items: baseline`).
- **When stacking text, space by the smaller text's height** (roughly the smaller line-height as the gap).
- **Sentence case for labels and buttons**, not Title Case.
- **Match icon stroke to font weight.** A thin icon beside bold text looks sloppy.
- **Three text sizes per screen, body at least 16px.** The five styles are for the whole site; any one screen uses three of them.
- **Kern big type:** at display sizes, tighten awkward pairs (AV, To, Ly) by hand or with `font-kerning: normal` and a small negative tracking. Loose pairs look broken at 80px.
- **Fonts with character, five text styles max.** Pick a typeface with a point of view over the default sans, then define about five styles (display, heading, body, small, label) and use only those. Ten near-identical sizes is a tell.
- **Two weights: 400 and 500**, 600 at most for rare emphasis. No 700–900 headings; hierarchy comes from size and colour.
- **Tracking:** 0 under 16px; negative only from 40px (-0.02em) and 56px (-0.03em). Never tighten small text.
- **No accented word in a heading** (one word in italic, colour or a highlight). A heading is one weight, one style, one colour; add stress with a line break or a second line at a second size. No italic for emphasis in body either.
- **Size the headline by its length:** ≤20 characters at full display size, 21–50 display, 51–90 a step down or split at the sense break, over 90 rewrite. `text-wrap: balance` on headings, `pretty` on body. Check every manual `<br>` and lone last word at 375px and 1280px.

## 6. Spacing and layout

- **Lay out on a 12-column grid** (`grid-template-columns: repeat(12, 1fr)`) and snap blocks to column spans, using the same few gaps everywhere (pick 3–4 spacing values and stop). Elements that line up across sections read as designed; centred stacks of cards read as generated.
- **Nested radii:** inner radius = outer radius − padding.
- **Optical centring:** triangles and play icons look off-centre when mathematically centred. Nudge them toward the point (`translateX(~8–15%)`).
- **Optical size:** circles and pointed shapes look smaller than squares of the same size, so let them overshoot by about 3–5%. Icons with heavy fills look bigger than outline ones, so match the stroke and visual weight across a set.
- **Proximity:** a value sits closer to its own label than to the next item (price under its drink, not floating halfway to the next one).
- **Inset dividers:** in lists with avatars or icons, start the divider line where the text starts, not at the edge.
- **Hang punctuation:** opening quote marks and bullets sit outside the text edge (`hanging-punctuation: first` where supported, or a negative indent) so the text block stays aligned.
- **Headings have more space above than below**, so they belong to the content they introduce.
- **Buttons:** more padding on the sides than top/bottom (roughly 2:1), and text size about half the button height.
- **Shadows:** layer several small, soft shadows instead of one big one.
- **Carousels/horizontal scrollers:** fade the edges with `mask-image: linear-gradient(...)`.
- **Mobile height:** use `dvh` (or `svh`) instead of `100vh` to avoid Safari's toolbar issues.
- **Tables:** right-align numbers and use `font-variant-numeric: tabular-nums` so digits line up.
- **Back to top on long pages:** anything over about three screens, or with pinned or scroll-driven sections, gets one. A real `<a href="#top">` or `<button>` named "Back to top", at least 44px, fixed in a bottom corner clear of chat widgets, cookie bars and the footer's links. It fades in (opacity and transform only) once the first screen has scrolled away, scrolls smoothly but jumps under `prefers-reduced-motion`, and moves focus to the top of the page or the skip-link target.
- **Multiples of 4** for every margin, padding, gap and fixed height (2 inside small controls). Hunt one-offs like `mt-[13px]` and snap them.
- **Density:** compact panels ~16 padding, cards 20–24, page edges 24–32. Rows 32 compact, 36 default, 40–44 touch; one height per list.
- **Radius scale by size:** tag 4–6, input/button 8–10, card 12–16, panel 14–20. Not everything is a pill.
- **Surface ladder:** whitespace, then a hairline, then a tinted well, then a card. Cards only for things that are independently interactive. No card in a card, no border plus wide soft shadow, and an elevated surface is never darker than its canvas.

## 7. Forms, copy and CTAs

- **Labels above fields.** Placeholders disappear when you type, so they're never the label.
- **Buttons say what they do.** "Create account", "Send invoice", not "Submit".
- **Every empty state gets a CTA** that gets the user out of it.
- **Landing page CTA: make it bigger than feels normal.**
- **States never shift layout.** Keep the border width fixed and draw focus with `outline`. Inputs match the height of the button beside them. Reserve `min-height: 1lh` for helper/error text. Disabled: `opacity: .55`, `cursor: not-allowed`, plus the native attribute.
- **Every control ships eight states:** default, hover, focus-visible, active, disabled, loading, error, success.

## 8. Hierarchy between controls

- **Controls in a row shouldn't all look the same.** Rank them by role: what the user is looking at (the main scope or filter) is the most prominent; what they're working on is a normal control; settings that rarely change are quiet (ghost style until hover).
- **If it can't be clicked, don't style it like it can.** Status and metadata get no pill, border or shadow; show them as plain muted text.
- **Rarely used options get small and move next to what they affect.** Don't give them a place in the headline area.
- **Group related actions behind one verb.** Several buttons that do variations of the same thing become one menu ("Export ▾", "Share ▾"), with a short description under each option.
- **Put rare actions in an overflow (⋯) menu**, with destructive ones last and separated.
- **Offer presets before fine controls.** Give two or three named starting points; detailed settings sit beneath them.
- **Use progressive disclosure.** Advanced sections are closed by default; long content folds, with the most-used part open.
- **Shortcuts become small keycaps**; counts and meta become quiet muted text.
- **Table rows need four distinct states:** header, value, selected, keyboard focus.

## 9. Icons and logos

- **Use real logos for third-party brands** (services, platforms, partners) instead of their name in text. Take them from official or approved assets, size them by height, and keep one height per context.
- **Give recurring concepts a simple icon** from one consistent set: same grid, `currentColor`, stroke matched to the font weight.
- **Icons go beside words, not instead of them**, unless the icon is universally understood.
- **The same thing always gets the same icon and colour**, across every screen and anything exported.
- **Icons 16 or 18px, 1.5 stroke, coloured by their text role**, never their own colours. Same icon box width on every row, fixed 8–10px gap to the label. Categories that need colour get a small status dot.
- **Logo = product name in the main family + one flat, single-colour mark.** Gradient tiles, sparkles, glossy orbs get redrawn flat.

## 10. Data display

- **Bars start at zero.** A bar chart whose axis starts at 95 turns 100 against 110 into 'tripled'. Lines may zoom in, but say so and label the axis.
- **Crop images on the point of interest** (`object-position` on the eyes, the product or the action), never the centre by default. On text over photos, darken only the part under the text.

- **Show parts of a whole visually.** Shares and splits read faster as bars or a single stacked bar than as a list of numbers.
- **Show headline figures as large tiles**, and make one of them the clear focal point.
- **Fade zeros and empty values** in tables so the meaningful numbers stand out.
- **Show change as small up/down chips** (+2, −1) beside the value, not in a separate column.
- **Put explanations in hover/tap (i) tips**, not in paragraphs above the content.

## 11. Review scope

- **Review everything the product outputs**, not just the screens: PDFs, emails, spreadsheets, notifications and exported text get the same wording, naming and brand check.
- **Check anything external-facing for internal names** (codebases, hosting, internal tools, code names) before it goes out.
- **Long pages need a way back up.** A review of a page longer than about three screens reports a missing back-to-top control (section 6).

---

## Review output format

```
## UI polish review: <page/component>

### Fixed
- [Motion] Dropdown 400ms → 200ms, exit 140ms (Menu.tsx:42)
- [Colour] Neutrals moved to blue-tinted OKLCH scale (globals.css:10)
...

### Left as is (with reason)
- Hero has no parallax: page is mostly mobile traffic.

### Worth considering
- One or two bigger changes that need the owner's call.
```

---
Some rules adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0, changes made) and [Hallmark](https://github.com/Nutlope/hallmark) by Nutlope (MIT).
