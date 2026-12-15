---
name: ui-responsive
description: Make websites, apps and dashboards built with Claude work as well on a phone as on a laptop. Covers testing widths, fluid layout and type, thumb reach and touch targets, hover effects on touch screens, mobile viewport units and safe areas, art-directed images, navigation, tables and charts on small screens, and mobile forms. Use when asked to make something responsive or mobile-friendly, when a page breaks on a phone, or alongside the other ui- skills in a full review.
---

# UI responsive

Most people will see your page on a phone first, often one-handed, often on a train. Claude tends to design at laptop width and squeeze it down. Design for the small screen as a first-class layout, not a compressed one. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Reviewing an existing page or app:**
1. **Look at it at these widths:** 360, 390 (most phones), 768 (tablet portrait), 1024, 1280 and 1440 or wider. Use the browser's device toolbar, then a real phone if you have one. Also check a phone in landscape.
2. Go through the sections below, note every problem with the width it appears at and the file/line, fix it, and report in the format at the end.
3. Screenshot the before and after at 390 px. That's the view most people get.

**Building something new:** write the mobile CSS first and add `min-width` media queries as the screen grows. It's easier to add space than to take it away.

---

## 1. Layout

- **Fluid by default.** Percentages, `fr`, `minmax()` and `auto-fit` grids (`grid-template-columns: repeat(auto-fit, minmax(280px, 1fr))`) instead of fixed pixel widths.
- **Container queries for components** (`container-type: inline-size` and `@container`), so a card lays itself out by the space it's given, not the screen size. The same card then works in a sidebar and a full-width grid.
- **Breakpoints where the content breaks,** not at device names. Widen the window until something looks wrong; that's the breakpoint.
- **Keep line length between about 45 and 75 characters** (`max-width: 65ch` on text blocks). A paragraph stretched across a 1440 px screen is hard to read.
- **Reorder for mobile when the order matters.** On a phone, the call to action often belongs above the supporting image, not below it. Change the source order or use grid areas; don't hide content.
- **Nothing scrolls sideways** at 320 px, except data tables, maps and deliberate carousels.
- **`overflow-x: clip` on `html` and `body`**, never `hidden` (it breaks `position: sticky`). No `100vw` widths. Image grid tracks use `minmax(0, 1fr)`; flex children that must shrink get `min-width: 0`; display headings get `overflow-wrap: break-word`.
- **Test at 1920×1080 too.** Cap the container around 1360–1520px so only the gutters grow, keep column counts above 1440, and give any `vw`-sized visual a `max-width`.

## 2. Type

- **Fluid type with `clamp()`:** `font-size: clamp(2.25rem, 1.2rem + 4vw, 5rem)` scales smoothly between a minimum and a maximum instead of jumping at breakpoints.
- **Body text at least 16 px on mobile.** Inputs under 16 px make iOS zoom in when tapped.
- **Huge display type needs a mobile check.** A 12vw headline is 45 px on a phone and wraps onto five lines; set a sensible `clamp()` minimum and watch for single words on a line.
- **Tighter margins on small screens:** 16 to 24 px page padding on phones, more on desktop.

## 3. Touch and thumbs

- **Tap targets 44 × 44 px minimum** with at least 8 px between them. Small text links in a row are the usual failure.
- **Put primary actions where thumbs reach:** the bottom half of the screen on phones. A sticky bottom bar for the main action works well on long pages and in apps.
- **Hover doesn't exist on touch.** Wrap hover effects in `@media (hover: hover)` and make sure everything a hover reveals is also reachable by tap. No menus that only open on hover.
- **Swipe is a bonus, never the only way.** Carousels also get buttons; dismissable cards also get a close button.
- **No double-tap delay problems:** keep `<meta name="viewport" content="width=device-width, initial-scale=1">` and never disable zoom.

## 4. Mobile viewport

- **Use `svh` / `dvh` instead of `100vh`** for full-height sections, so mobile browser toolbars don't cut them off. `svh` for layout that shouldn't jump, `dvh` when it should track the toolbar.
- **Respect the notch and home bar:** `padding-bottom: env(safe-area-inset-bottom)` on sticky bottom bars, and `viewport-fit=cover` in the viewport meta if you draw edge to edge.
- **The on-screen keyboard covers half the screen.** Make sure the field being typed in and its submit button stay visible; don't fix the submit button to the bottom of a long form.

## 5. Images and media

- **Art-direct, don't just shrink.** A wide hero crop that works on desktop often loses the subject on a phone. Use `<picture>` with a different crop per breakpoint, or `object-position` to keep the subject in frame.
- **Serve smaller files to smaller screens** with `srcset` and `sizes` (see ui-speed).
- **Background video and heavy effects off on small screens** unless they're the point of the page. Swap to a poster image.

## 6. Navigation

- **Collapse into a menu button below the width where items fit comfortably,** usually around 900 px. Don't let nav items wrap onto two lines.
- **The menu button is labelled** ("Menu" text, or `aria-label`) and at least 44 px.
- **The open menu covers the screen or a large sheet,** with big tap targets, the main action included, and a clear close.
- **Sticky headers stay short on mobile** (56 to 64 px) and can hide on scroll down, reappear on scroll up.
- **Button labels and primary nav never wrap** anywhere from 320 to 1920 (shorten, then `white-space: nowrap`).
- **Only one `position: sticky; top: 0`.** A second sticky element sits at `top: var(--nav-height)`.

## 7. Tables, charts and dashboards

- **Wide tables:** keep them as tables with horizontal scroll inside a container, a sticky first column and a visible hint that it scrolls (a fade on the right edge). Or switch to stacked cards with labels when each row is read on its own.
- **Charts get simpler, not smaller.** Fewer gridlines, fewer series, larger labels, and the key number written above the chart. A 12-series line chart can't be read at 360 px; show the top three and an "all" toggle.
- **Dashboard tiles go to one or two columns,** most important first. Filters move into a sheet behind one button.
- **A dense preview gets fewer rows and columns on mobile**, not zoomed out; no text inside it under 11px.

## 8. Forms on mobile

- **Correct `type` and `inputmode`** so the right keyboard appears: `email`, `tel`, `inputmode="numeric"` for codes and postcodes-with-numbers, `inputmode="decimal"` for amounts.
- **`autocomplete` on every field** that has a standard value (name, email, phone, address, card details).
- **One column.** Side-by-side fields are fine on desktop and fiddly on a phone, except short pairs like expiry month and year.
- **Labels above fields,** never beside them on mobile.
- **Big, full-width submit buttons** on phones.

## 9. Effects and motion on small screens

- **Scale effects with the screen.** A wordmark at 25vw or a 30px blur designed at 1440 px may be too small or too heavy at 390 px; check every signature moment at phone width.
- **Turn off what phones can't afford:** large `backdrop-filter` areas, heavy parallax, canvas effects. Keep the idea, lose the cost.
- **Pinned scroll sections need a sane height** on mobile; 300svh of pinned scrolling on a phone feels like being stuck.

---

## Review output format

```
## UI responsive review: <page>

### Checked at
360 · 390 · 768 · 1024 · 1280 · 1440 · 390 landscape

### Fixed
- [Layout] Pricing grid now auto-fit minmax(260px, 1fr), no sideways scroll at 360 (Pricing.tsx:12)
- [Touch] Footer links 28px → 44px targets (Footer.tsx:30)
- [Viewport] Hero height 100vh → 100svh (Hero.css:4)

### Left as is (with reason)
- Comparison table scrolls sideways on phones: 7 columns, stacked cards would hide the comparison.

### Worth considering
- A sticky "Book a call" bar on mobile; the only CTA is currently at the bottom of the page.
```

---
Some rules adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0, changes made) and [Hallmark](https://github.com/Nutlope/hallmark) by Nutlope (MIT).
