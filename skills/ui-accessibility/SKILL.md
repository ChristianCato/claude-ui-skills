---
name: ui-accessibility
description: Make websites, apps and dashboards built with Claude usable by everyone, to WCAG 2.2 AA. Checks contrast, keyboard use and focus, semantic HTML, forms, images, motion, touch target size, ARIA, zoom and reflow, then fixes what fails and reports it. Use when asked to check accessibility or a11y, make something usable with a keyboard or screen reader, before shipping anything public, or alongside ui-polish, ui-copy and ui-speed in a full review.
---

# UI accessibility

Around one in four people in the UK reports a disability, and everyone is temporarily impaired sometimes: a broken arm, bright sunlight on a phone, a slow connection, a baby in one hand. Accessible interfaces are easier for all of them. Every rule below maps to WCAG 2.2 level AA unless it says otherwise; break one only with a clear reason, and never break one to make something look cleaner.

## How to use this skill

**Reviewing an existing page or app:**
1. **Run an automated check** to catch the obvious failures:
   ```bash
   npx lighthouse <url> --only-categories=accessibility --output=json --output-path=./a11y.json --chrome-flags="--headless=new"
   ```
   or `npx @axe-core/cli <url>`. Automated tools find roughly a third of real problems. They're the start, not the verdict.
2. **Do the manual checks** in section 10: keyboard only, 200% zoom, a screen reader pass.
3. Go through sections 1 to 9, note every failure with file/line and the WCAG criterion, fix it, and report in the format at the end.

**Building something new:** use native HTML elements first and most of this comes for free.

---

## 1. Colour and contrast

- **Body text: at least 4.5:1** against its background. **Large text** (24px, or 19px bold) **at least 3:1**. (1.4.3)
- **UI parts at least 3:1:** input borders, icons that carry meaning, focus rings, chart lines against the background. (1.4.11)
- **Check the worst spot,** not the average: text over photos, gradients and textures. Add a scrim or shadow behind text on images.
- **Never use colour alone** to carry meaning. Errors get an icon and text as well as red; chart series get labels or patterns as well as colours; links in body text get an underline. (1.4.1)
- Placeholder text and disabled-looking grey text are the most common failures. If people need to read it, it needs 4.5:1.

## 2. Keyboard and focus

- **Everything works with a keyboard alone:** every link, button, menu, slider, modal, tab and custom widget, in a logical order that follows the visual order. (2.1.1, 2.4.3)
- **No keyboard traps.** Tab can always move on, and Escape closes overlays. (2.1.2)
- **A visible focus indicator on everything focusable.** Use `:focus-visible` with a 2px or thicker outline that has 3:1 contrast, offset from the element. Never `outline: none` without a replacement. (2.4.7)
- **Focus isn't hidden** under sticky headers, cookie banners or chat widgets. Add `scroll-padding-top` equal to the sticky header's height. (2.4.11, new in 2.2)
- **A "Skip to content" link** as the first focusable element on pages with navigation. (2.4.1)
- **Modals:** focus moves into the dialog when it opens, stays trapped inside while open, and returns to the button that opened it when it closes. The native `<dialog>` element with `showModal()` does most of this for you.

## 3. Semantic structure

- **Real elements for real jobs.** `<button>` for actions, `<a href>` for navigation. Never a `<div onclick>`. A div can't be focused, doesn't respond to Enter or Space, and tells a screen reader nothing.
- **One `<h1>` per page and headings in order** (h1 → h2 → h3, no skipping for size). Style headings with CSS, choose the level by structure. (1.3.1)
- **Landmarks:** `<header>`, `<nav>`, `<main>`, `<footer>`, and `<section>` with a heading. Screen reader users jump between them.
- **Lists are lists, tables are tables.** Data tables get `<th>` with `scope`, and a `<caption>`. Never use a table for layout.
- **`<html lang="en-GB">`** (or the right language), and a unique, descriptive `<title>` on every page. (3.1.1, 2.4.2)

## 4. Forms

- **Every input has a visible `<label>`** tied to it with `for`/`id`. Placeholders are not labels. (1.3.1, 3.3.2)
- **Errors are text, next to the field, linked with `aria-describedby`,** and say how to fix it. Move focus to the first error, or to an error summary at the top, on submit. (3.3.1, 3.3.3)
- **The right `autocomplete` values** (`name`, `email`, `tel`, `postal-code`, `current-password`) so browsers and password managers can fill them. (1.3.5)
- **The right input types** (`email`, `tel`, `url`, `number` only for real numbers), which also bring up the right phone keyboard.
- **Don't make people re-enter information** they already gave in the same process. Pre-fill it or let them pick it. (3.3.7, new in 2.2)
- **Logins don't depend on memory or puzzles.** Allow paste into password fields and support password managers. (3.3.8, new in 2.2)
- **Group related controls** (radio buttons, address parts) in a `<fieldset>` with a `<legend>`.

## 5. Images and media

- **Informative images get `alt` text that says what matters** in context ("Bar chart: applications doubled in March"), not "image of". **Decorative images get `alt=""`** so screen readers skip them. (1.1.1)
- **Icon-only buttons need an accessible name:** `aria-label="Close"` or visually hidden text.
- **Video has captions;** audio-only content has a transcript. (1.2.2)
- **Nothing plays sound automatically.**
- **Anything that moves, scrolls or auto-updates for more than five seconds** (carousels, marquees, tickers) has a pause control. (2.2.2)

## 6. Motion

- **Respect `prefers-reduced-motion`.** Remove parallax, scroll-jacking, large movement and autoplaying animation; keep opacity fades and instant state changes. (2.3.3, AAA but expected)
- **Nothing flashes more than three times a second.** (2.3.1)
- **Scroll-driven effects never hide content** from people who don't scroll smoothly. Everything must be readable at every scroll position, including with reduced motion.

## 7. Touch targets and pointer use

- **Targets at least 24 × 24 CSS px** with spacing between them (2.5.8, new in 2.2). **Aim for 44 × 44** for anything primary or on mobile.
- **Anything done by dragging has a single-pointer alternative** (buttons beside a slider, arrows on a sortable list). (2.5.7, new in 2.2)
- **Hover-only content** (tooltips, menus) is also reachable by focus and tap, can be dismissed with Escape, and doesn't vanish when the pointer moves onto it. (1.4.13)
- **Actions fire on release, not press,** so people can slide off to cancel. Native buttons do this already. (2.5.2)

## 8. ARIA, only when HTML can't

- **The first rule of ARIA is not to use it** when a native element does the job. A wrong ARIA role is worse than none.
- **Toggles and disclosure buttons** use `aria-expanded`, and `aria-controls` where it helps.
- **Live updates** (toasts, form status, "Saved", search result counts) go in an `aria-live="polite"` region so they're announced. Use `role="alert"` only for urgent errors.
- **Custom widgets** (tabs, comboboxes, menus) follow the [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) patterns, including their keyboard behaviour. If you can't implement the full pattern, use a simpler native control.
- **Hide decorative duplicates** (split-letter animations, icon fonts) with `aria-hidden="true"` and put the real text in an `aria-label` on the parent.

## 9. Zoom, reflow and text spacing

- **Works at 200% browser zoom** with nothing cut off or overlapping. (1.4.4)
- **Reflows to a single column at 320 CSS px wide** (that's 1280 px at 400% zoom) with no horizontal scrolling, except for data tables and maps. (1.4.10)
- **Survives increased text spacing** (line height 1.5, paragraph spacing 2×, letter spacing 0.12em, word spacing 0.16em) without text clipping. Don't fix heights on text containers. (1.4.12)
- **Never disable zoom** (`maximum-scale=1` or `user-scalable=no` in the viewport meta).

## 10. Manual checks (ten minutes, every time)

1. **Keyboard only:** unplug the mouse. Tab through the whole page. Can you see where you are at every step? Can you open and close everything? Do you ever get stuck?
2. **Zoom to 200%,** then narrow the window to phone width. Does anything overlap or disappear?
3. **Screen reader skim:** NVDA (free, Windows) or VoiceOver (built in, Mac and iPhone). List the headings and landmarks. Do they describe the page? Do buttons say what they do?
4. **Reduced motion on:** turn it on in the OS settings and reload. Is everything still visible and usable?
5. **Greyscale:** view the page in greyscale (most OSes have a colour filter setting). Can you still tell states and chart series apart?

## Why it matters beyond doing the right thing

In the UK the Equality Act 2010 requires reasonable adjustments, and public sector sites must meet WCAG 2.2 AA. The European Accessibility Act has applied since 28 June 2025 to many consumer-facing digital services sold in the EU, including e-commerce and banking. The same structure that helps a screen reader also helps search engines and people skimming on a phone.

---

## Review output format

```
## UI accessibility review: <page>

### Automated
- Lighthouse accessibility: 71 → 98

### Fixed
- [Contrast] Placeholder text 2.8:1 → 4.7:1 (forms.css:22) · 1.4.3
- [Keyboard] Menu button was a div; now <button> with aria-expanded (Nav.tsx:18) · 2.1.1, 4.1.2
- [Focus] Added :focus-visible ring, 2px, 3.4:1 (globals.css:40) · 2.4.7

### Manual checks
- Keyboard: pass after fixes. Zoom 200%: pass. NVDA headings: pass. Reduced motion: pass.

### Left as is (with reason)
- Embedded map has no keyboard alternative: added the address as text beside it instead.

### Worth considering
- The date picker is a custom widget; swapping to <input type="date"> would remove 3 issues and 40 KB.
```
