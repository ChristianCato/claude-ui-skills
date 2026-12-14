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

**Building something new:** treat every section as the baseline spec. Apply it from the first line of CSS.

Always respect `prefers-reduced-motion`: wrap non-essential animation in `@media (prefers-reduced-motion: no-preference)` or tone it down to opacity-only.

---

## 1. Remove the AI tells (do this first)

- **Redundant eyebrows:** if the small label above a headline repeats the headline, delete it.
- **Borders around everything** make the page feel boxed in. Remove unnecessary hairlines; use spacing and surface colour to group instead.
- **Pulsing green "live" dots:** remove them unless something is genuinely live.
- **Generic glow** (blurred coloured blob behind a card or hero): replace with an elegant, considered gradient.
- **Flat, smooth gradients** feel digital. Add subtle grain/noise texture (an SVG `feTurbulence` overlay at low opacity works).
- **Nothing stands out:** fix the visual hierarchy. One clear focal point per view, and enlarge the primary CTA.
- **Cramped:** open up leading and spacing so components breathe.
- **Three identical cards with emoji icons:** let the content set the layout (four items, four columns) and give card styling only to the thing that has to stand out.
- **Same radius, shadow and fade-up on every block:** vary them by importance. If everything is a card that slides in, nothing is.
- **Default font and everything centred:** pick type that suits the subject and left-align by default. Swapping the font alone won't fix a page with no other decisions in it.
- **The "less AI" defaults are tells too:** warm cream with a serif and terracotta accent, or near-black with one acid-green highlight.
- **Decoration instead of substance:** replace stock illustrations, abstract blobs and numbered markers (01 / 02 / 03) on things that aren't a sequence with real material from the subject: actual screens, real names, real units, real numbers.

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

## 5. Typography

- **Left-align long paragraphs.** Never centre body copy longer than two or three lines.
- **Body text stays regular weight.** If everything's bold, nothing stands out.
- **Headlines get tighter line-height** than body (e.g. 1.05–1.2 vs 1.5–1.7). Large headlines often want slight negative letter-spacing.
- **Align mixed text sizes on the baseline**, not the centre (`align-items: baseline`).
- **When stacking text, space by the smaller text's height** (roughly the smaller line-height as the gap).
- **Sentence case for labels and buttons**, not Title Case.
- **Match icon stroke to font weight.** A thin icon beside bold text looks sloppy.

## 6. Spacing and layout

- **Nested radii:** inner radius = outer radius − padding.
- **Headings have more space above than below**, so they belong to the content they introduce.
- **Buttons:** more padding on the sides than top/bottom (roughly 2:1), and text size about half the button height.
- **Shadows:** layer several small, soft shadows instead of one big one.
- **Carousels/horizontal scrollers:** fade the edges with `mask-image: linear-gradient(...)`.
- **Mobile height:** use `dvh` (or `svh`) instead of `100vh` to avoid Safari's toolbar issues.
- **Tables:** right-align numbers and use `font-variant-numeric: tabular-nums` so digits line up.

## 7. Forms, copy and CTAs

- **Labels above fields.** Placeholders disappear when you type, so they're never the label.
- **Buttons say what they do.** "Create account", "Send invoice", not "Submit".
- **Every empty state gets a CTA** that gets the user out of it.
- **Landing page CTA: make it bigger than feels normal.**

## 8. Hierarchy between controls

- **Controls in a row shouldn't all look the same.** Rank them by role: what the user is looking at (the main scope or filter) is the most prominent; what they're working on is a normal control; settings that rarely change are quiet (ghost style until hover).
- **If it can't be clicked, don't style it like it can.** Status and metadata get no pill, border or shadow; show them as plain muted text.
- **Rarely used options get small and move next to what they affect.** Don't give them a place in the headline area.
- **Group related actions behind one verb.** Several buttons that do variations of the same thing become one menu ("Export ▾", "Share ▾"), with a short description under each option.
- **Put rare actions in an overflow (⋯) menu**, with destructive ones last and separated.
- **Offer presets before fine controls.** Give two or three named starting points; detailed settings sit beneath them.
- **Use progressive disclosure.** Advanced sections are closed by default; long content folds, with the most-used part open.

## 9. Icons and logos

- **Use real logos for third-party brands** (services, platforms, partners) instead of their name in text. Take them from official or approved assets, size them by height, and keep one height per context.
- **Give recurring concepts a simple icon** from one consistent set: same grid, `currentColor`, stroke matched to the font weight.
- **Icons go beside words, not instead of them**, unless the icon is universally understood.
- **The same thing always gets the same icon and colour**, across every screen and anything exported.

## 10. Data display

- **Show parts of a whole visually.** Shares and splits read faster as bars or a single stacked bar than as a list of numbers.
- **Show headline figures as large tiles**, and make one of them the clear focal point.
- **Fade zeros and empty values** in tables so the meaningful numbers stand out.
- **Show change as small up/down chips** (+2, −1) beside the value, not in a separate column.
- **Put explanations in hover/tap (i) tips**, not in paragraphs above the content.

## 11. Review scope

- **Review everything the product outputs**, not just the screens: PDFs, emails, spreadsheets, notifications and exported text get the same wording, naming and brand check.
- **Check anything external-facing for internal names** (codebases, hosting, internal tools, code names) before it goes out.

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
