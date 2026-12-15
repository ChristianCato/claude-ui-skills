---
name: ui-speed
description: Make websites, apps and dashboards built with Claude load fast and feel instant. Measures Core Web Vitals (LCP, INP, CLS) with Lighthouse, then fixes images, fonts, layout shift, JavaScript, third-party scripts and animation performance, and reports the before and after numbers. Use when asked to speed up a page, check performance, fix a slow or janky page, prepare something to ship, or alongside ui-polish and ui-copy in a full review.
---

# UI speed

A page that looks great and takes four seconds to show anything has already lost most of the people it was built for. Speed is part of the design. Every rule below is a default; break one only with a clear reason.

## How to use this skill

**Reviewing an existing page or app:**
1. **Measure first.** Run Lighthouse in mobile mode (it throttles to a mid-range phone on a slow connection, which is the honest test):
   ```bash
   npx lighthouse <url> --only-categories=performance --form-factor=mobile --output=json --output-path=./lighthouse.json --chrome-flags="--headless=new"
   ```
   For a local file, serve it first (`npx serve .` or `python -m http.server`). Read `audits` in the JSON for the specific offenders: `largest-contentful-paint-element`, `layout-shifts`, `render-blocking-resources`, `uses-responsive-images`, `unused-javascript`, `third-party-summary`.
2. If the site is live and has traffic, also check field data from real users at [PageSpeed Insights](https://pagespeed.web.dev/). Lab scores and field scores often disagree; the field data is what Google uses.
3. Go through the sections below in order. Fix the biggest win first (usually the hero image or a third-party script).
4. Measure again with the same command. Report the before and after numbers in the format at the end. A fix without a number is a guess.

**Building something new:** treat every section as the baseline spec. The cheapest speed is never shipping the weight in the first place.

---

## 1. The targets

Google's Core Web Vitals, measured at the 75th percentile of real visits:

| Metric | What it measures | Good | Poor |
| --- | --- | --- | --- |
| **LCP** (Largest Contentful Paint) | When the main thing on screen (usually the hero image or headline) has rendered | ≤ 2.5 s | > 4 s |
| **INP** (Interaction to Next Paint) | How long the page takes to react visibly after a tap, click or key press | ≤ 200 ms | > 500 ms |
| **CLS** (Cumulative Layout Shift) | How much things jump around while loading | ≤ 0.1 | > 0.25 |

Budgets to build against, for a marketing page on mobile:
- **Total page weight under 1.5 MB** on first load, with the hero image under 200 KB.
- **JavaScript under 150 KB compressed** before the first interaction. Most landing pages need far less.
- **No more than two font families and four font files.**
- **Lighthouse performance score of 90 or more** on mobile. Dashboards and apps behind a login can accept less, but not below 70.

## 2. Images (usually the biggest win)

- **Serve modern formats.** AVIF first, WebP as fallback, through `<picture>`. JPEG only as the last fallback.
- **Serve the right size.** Use `srcset` and `sizes` so a phone never downloads a 2400 px photo. A 4000 px original straight from a camera is the most common single cause of a slow page.
- **Always set `width` and `height`** (or `aspect-ratio` in CSS) so the browser reserves the space and nothing jumps when the image arrives.
- **Never lazy-load the hero.** Give the LCP image `fetchpriority="high"` and no `loading="lazy"`. Lazy-load everything below the fold with `loading="lazy"` and `decoding="async"`.
- **Preload the hero if it's a CSS background** (`<link rel="preload" as="image" href="..." fetchpriority="high">`), because the browser can't discover it until the CSS loads.
- **Icons and logos as SVG**, inline or in a sprite, not PNG.
- **Video:** no autoplaying hero video on mobile data unless it's tiny. Use a poster image, `preload="none"`, and muted, compressed MP4/WebM under 2 MB.

## 3. Fonts

- **WOFF2 only**, and subset to the characters you use (Latin is usually enough).
- **Preload the one font used above the fold** (`<link rel="preload" as="font" type="font/woff2" crossorigin>`). Not all of them.
- **`font-display: swap`** for body text so words show immediately in the fallback font. Use `optional` for decorative display fonts if a flash of the fallback looks wrong.
- **Stop the swap from moving the layout:** match the fallback's metrics with `size-adjust`, `ascent-override` and `descent-override` on an `@font-face` for the fallback.
- **Self-host where you can.** If you use Google Fonts, add `preconnect` to `fonts.googleapis.com` and `fonts.gstatic.com`, and request only the weights you use.
- **A variable font** often replaces three or four static files with one.

## 4. Layout shift

- **Reserve space for everything that loads late:** images, ads, embeds, cookie banners, "we're hiring" bars. Use fixed heights or `aspect-ratio`.
- **Never insert content above what someone is reading.** Banners and notices go in reserved space or overlay without pushing.
- **Skeletons must be the same size as what replaces them.** A skeleton that's 40px shorter than the real card is a layout shift with extra steps.
- **Animate with `transform`**, never by changing `top`, `height` or `margin`, which shifts everything around it.

## 5. JavaScript

- **Ship less.** Check what's in the bundle (`npx vite-bundle-visualizer`, `npx source-map-explorer`, or the Next.js bundle analyser). Replace heavy libraries used for one small job: a date library for one format, a full animation library for one fade, a full icon set for six icons.
- **Load heavy features on demand** with dynamic `import()`: charts, maps, editors, video players.
- **Defer everything that isn't needed to paint the page:** `defer` on scripts, `type="module"`, nothing render-blocking in `<head>` except critical CSS.
- **Keep interactions fast (INP).** Event handlers do the visible update first and push the rest later (`await scheduler.yield()` where supported, or `setTimeout(..., 0)`). Break up any task longer than 50 ms. Debounce search and filter inputs.
- **Third-party scripts are the usual INP and LCP killer:** tag managers, chat widgets, heatmaps, video embeds. Load them after the page is interactive (on idle or first interaction), use facades for chat and video (a static image that loads the real thing on click), and remove the ones nobody looks at.

## 6. CSS

- **Inline the small amount of CSS the first screen needs**, load the rest normally.
- **Remove unused CSS.** Tailwind does this by default; hand-written CSS and UI kits often ship hundreds of KB of unused rules.
- **No `@import` chains**, which load one stylesheet after another.
- **`content-visibility: auto`** with `contain-intrinsic-size` on long pages lets the browser skip rendering sections that are far off-screen.

## 7. Animation performance

Smooth motion is part of looking expensive. Janky motion looks cheap, however good the design.
- **Animate only `transform` and `opacity`.** They run on the compositor. Animating `width`, `height`, `top`, `left`, `margin`, `box-shadow` or large `filter` values makes the browser recalculate layout or repaint every frame.
- **`backdrop-filter` and big blurs are expensive.** Keep the blurred area small, don't stack them, and test on a mid-range Android phone, not a MacBook.
- **Scroll effects:** passive listeners and one `requestAnimationFrame` loop, or CSS scroll-driven animations. Never do layout reads and writes in a scroll handler.
- **Pause what's off-screen.** Stop canvas, video and looping animations when they leave the viewport (`IntersectionObserver`).
- **`will-change` sparingly**, only on elements about to animate, and remove it after.

## 8. Feel fast, not just measure fast

- **Respond within 100 ms** to every tap: a pressed state, a spinner inside the button, an optimistic update. Then do the work.
- **Skeletons beat spinners** for content that takes more than half a second, as long as they're the right size.
- **Prefetch the likely next page** on hover or with the Speculation Rules API (`<script type="speculationrules">`), so clicking feels instant.
- **Cache what doesn't change.** Hashed file names with `Cache-Control: public, max-age=31536000, immutable`.

### App-level fixes (when it's an app, not a page)
- Skeleton screens while data loads; debounce search (~250 ms); paginate big API results; stream AI answers token by token.
- Fire independent requests in parallel, not one after another; fetch shared data once instead of in every component.
- Give every outside API a timeout; push slow work (emails, exports) to a background queue.
- Select only the columns you need; pool database connections; cache hot reads (e.g. Redis); let the browser cache static assets.
- Render on the server or at build time where you can; split the JS bundle by route.
- Trace one slow request end to end before guessing, measure real users' load times, and test on a low-end phone, not your laptop on Wi-Fi.

## 9. Delivery

- **Compression on** (Brotli or gzip) and a CDN in front. Most hosts (Vercel, Netlify, Cloudflare) do both by default; check the response headers.
- **`preconnect` only to origins needed for the first screen**, at most three or four.
- **No redirect chains** on the main URL (`http` → `https` → `www` → final is three round trips before anything loads).

## 10. Dashboards and data-heavy tools

- **Aggregate on the server.** Send the 30 numbers the chart needs, not 30,000 rows for the browser to sum.
- **Virtualise long tables** (render only the visible rows) once you pass a few hundred rows.
- **Load the first view fast, then the rest.** KPI tiles first, then charts, then the detail table.
- **Show when data was last updated** so a cached view doesn't look broken.

---

## Review output format

```
## UI speed review: <page>

### Scores (Lighthouse mobile)
| Metric | Before | After |
| --- | --- | --- |
| Performance | 54 | 93 |
| LCP | 4.8 s | 1.9 s |
| INP / TBT | 410 ms | 90 ms |
| CLS | 0.21 | 0.02 |
| Page weight | 3.9 MB | 0.9 MB |

### Fixed
- [Images] Hero JPEG 2.1 MB → AVIF 140 KB with srcset, fetchpriority high (Hero.tsx:14)
- [Fonts] 6 font files → 2, preloaded the display face (layout.tsx:8)
- [Third party] Chat widget now loads on first interaction (app.tsx:31)

### Left as is (with reason)
- Analytics tag stays in head: required by the client for consent mode.

### Worth considering
- Moving the hero video to a poster image on mobile would save another 1.6 MB.
```
