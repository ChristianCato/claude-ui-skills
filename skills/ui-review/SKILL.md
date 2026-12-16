---
name: ui-review
description: Run every Claude UI skill over a page, app or dashboard in the right order, score each area out of 100 before and after fixing, and produce one combined report plus a shareable HTML report card. Covers design (web-design or ui-dashboards), ui-polish, ui-copy, ui-responsive, ui-accessibility and ui-speed. Use when asked for a full UI review, to "review everything", get something ready to ship or share, score or audit a front-end, or when the user types /ui-review.
---

# UI review

One command for the whole set. It runs each skill, fixes what it finds, and scores the page before and after, so you can see how far it's come and what to do next. Scores are a guide to where the effort should go, not a grade to chase; never make a change just to move a number.

## How to run it

1. **Work out what you're reviewing.** Read `web-design/choosing.md` sections 1 and 2: the brief, who arrives and on what, what already exists, and the site type. That row says which design skill runs (`web-design` or `ui-dashboards`), whether PPC skills join in, and the motion budget the page is judged against. Skip passes that don't apply and say why. Ask only if the type is genuinely unclear.
2. **Score before changing anything.** Read the code, screenshot it at 390 px and 1440 px if a browser is available, and run Lighthouse once for performance and accessibility:
   ```bash
   npx lighthouse <url> --only-categories=performance,accessibility --form-factor=mobile --output=json --output-path=./.ui-review/lighthouse-before.json --chrome-flags="--headless=new"
   ```
   Then score every category using the rules below and keep the list of findings.
3. **Run the skills in this order,** applying each one's fixes before moving on, because earlier passes change what later ones see:
   1. Design: `web-design` or `ui-dashboards`
   2. `ui-polish`
   3. `ui-copy`
   4. `ui-responsive`
   5. `ui-accessibility`
   6. `ui-speed` (last, because the other passes add and remove weight)
4. **AI-look check.** The tells are spread across the passes above, so finish with one verdict on the whole page:
   - Run `no-ai-tells` (design and copy checks) and the swap test: put a competitor's name in. Would the page still fit?
   - If you can start a subagent, give a fresh one only the 390 px and 1440 px screenshots, with no transcript, and ask: "Does this look AI-generated? List every tell you see." The thread that built the page is its weakest reviewer.
   - Fix what it finds, adding each fix to the category it belongs to. Report the verdict as **Reads as designed** or **Still reads as AI**, with the tells that are left. It isn't a seventh score.
5. **Score again** the same way, with a second Lighthouse run saved as `lighthouse-after.json`.
6. **Write the report** in chat (format at the end) **and the HTML report card** (section 4).
7. **Save the scores to history** (section 5).

If the user only wants a score with no changes, do steps 1, 2, 4 (verdict only) and 7, and fill only the `after` scores in the report.

---

## 1. How each category is scored

Every category starts at 100. Each finding takes points off by severity:

| Severity | Points | Examples |
| --- | --- | --- |
| **Blocker** | −15 | Something can't be used: a form that can't be submitted on mobile, a menu a keyboard can't open, text unreadable on its background, a page that shifts while someone taps |
| **Major** | −8 | Clearly hurts the experience: no visual hierarchy, "Submit" on the main CTA, a hero photo cut off at 390 px, missing labels on inputs |
| **Minor** | −3 | Noticeable to a careful eye: linear easing, Title Case buttons, a tap target slightly small, a font file not preloaded |
| **Polish** | −1 | Small detail: nested radius off, a missing `tabular-nums`, an exit slower than its entrance |

The floor is 0. Two categories use Lighthouse instead:
- **Speed** is the Lighthouse mobile performance score.
- **Accessibility** is the lower of the Lighthouse accessibility score and 100 minus the manual-check deductions, because Lighthouse can't see most keyboard and screen reader problems.

**Overall** is the weighted average:

| Category | Weight |
| --- | --- |
| Design (web-design or ui-dashboards) | 20 |
| Polish | 20 |
| Accessibility | 20 |
| Copy | 15 |
| Responsive | 15 |
| Speed | 10 |

Be honest and consistent. The same issue gets the same severity every time, and a score of 100 means you looked hard and found nothing, not that you didn't look.

## 2. What the overall score means

| Score | Verdict | Meaning |
| --- | --- | --- |
| 90–100 | **Ship it** | Ready to share. Remaining items are taste. |
| 75–89 | **Nearly there** | Good, with a few things a client or user would notice. |
| 60–74 | **Needs a pass** | Works, but looks or reads generated in places. |
| Below 60 | **Not ready** | Something blocks use, or the page looks unfinished. |

## 3. What to do next

After the after-scores, list **the three fixes that would add the most points** to the overall score, with the points each is worth (severity points × the category weight ÷ 100, rounded up). These are the things left alone because they needed the owner's call, a new asset, or more time. This list is the point of the score: it tells whoever opens the report exactly where the next hour should go.

## 4. The HTML report card

Copy [`report-template.html`](report-template.html) from this skill's folder into the project as `.ui-review/report.html`. Replace the JSON inside `<script id="report-data" type="application/json">` with this review's data, keeping the same shape:

```json
{
  "project": "Northline Apprenticeships",
  "page": "Campaign landing page",
  "url": "https://example.com/apprenticeships",
  "date": "2026-12-15",
  "kind": "web-design",
  "before": { "design": 58, "polish": 52, "copy": 61, "responsive": 64, "accessibility": 71, "speed": 54 },
  "after":  { "design": 88, "polish": 91, "copy": 93, "responsive": 92, "accessibility": 96, "speed": 93 },
  "aiLook": { "designed": true, "tells": [] },
  "metrics": [ ["LCP", "4.8 s", "1.9 s"], ["CLS", "0.21", "0.02"], ["Page weight", "3.9 MB", "0.9 MB"] ],
  "fixed": [ { "category": "speed", "text": "Hero JPEG 2.1 MB → AVIF 140 KB, fetchpriority high", "where": "Hero.tsx:14" } ],
  "left":  [ { "text": "No parallax on the hero", "why": "Most traffic is mobile" } ],
  "next":  [ { "category": "design", "text": "Replace the stock hero photo with the real product", "points": 4 } ],
  "history": [ { "date": "2026-11-02", "overall": 57 } ]
}
```

The template works out the overall score, verdict and changes from this data, so the numbers can't disagree with each other. Category keys are `design`, `polish`, `copy`, `responsive`, `accessibility` and `speed`; `kind` is `web-design` or `ui-dashboards`. `aiLook` is the step 4 verdict: `designed` true or false, and `tells` lists what's left (empty if nothing). Leave `before` out if there was no before pass. Open the file in a browser to check it before you hand it over, and tell the user where it is.

### Area drill-downs

Clicking an area card opens a plain-English breakdown of that score. It is built from `details`, one entry per area you scored, keyed by area. Fill it for every scored area, not just the ones with problems:

```json
"details": {
  "copy": {
    "summary": "One or two plain sentences: what was wrong and what is true now.",
    "looked_at": ["Every headline, button, form label and error message", "Phrases that read as AI-written"],
    "deductions": [
      { "severity": "major", "points": 8, "status": "fixed", "text": "The main button said Submit", "where": "ApplyForm.tsx:58", "snippet": "- <button>Submit</button>\n+ <button>Start my application</button>" }
    ],
    "screenshot": "shots/copy.png",
    "caption": "What the screenshot shows"
  }
}
```

- Write for someone who doesn't code. `looked_at` lists what you actually opened, ran or clicked, not what the skill could have checked.
- Each finding you scored is one deduction, with the same `severity` and `points` as section 1 and `status` `fixed` or `open`. The open points should add up to 100 minus the after score, and the fixed points to the gap from before; the card shows the sum and labels any shortfall as small items not listed, so a gap is visible.
- `snippet` is the real code at `where`, copied and trimmed to about eight lines, never paraphrased or invented. A `-`/`+` pair of lines works well for a before and after.
- `screenshot` is optional: a path relative to `report.html` for something visible, saved in `.ui-review/shots/`. Take it with the browser you tested in.
- The `?public` view hides every file path and, for open deductions, the text and snippet too, leaving only severity and points. `summary` and `looked_at` stay visible, so don't describe an open problem there in a way that helps someone use it.
- Speed, and accessibility when Lighthouse sets it, don't come from deductions. Add `"basis": "Lighthouse mobile performance: 93, was 54"` to say where the number comes from, and list what moved it as deductions with `points` 0.

## 5. History

Keep `.ui-review/history.json` in the project: an array of `{ "date", "page", "overall", "scores" }`, one entry per review, newest last. Read it before writing the report card and pass the earlier entries for the same page in as `history`, so the card shows the trend. Add `.ui-review/lighthouse-*.json` to `.gitignore`; keep `history.json` and `report.html` if the team wants them in the repo.

---

## Report format in chat

```
## UI review: <page>

**60 → 92 · Ship it** (57 at the last review on 2 November)

| Area | Before | After |
| --- | --- | --- |
| Design | 58 | 88 |
| Polish | 52 | 91 |
| Copy | 61 | 93 |
| Responsive | 64 | 92 |
| Accessibility | 71 | 96 |
| Speed | 54 | 93 |

**AI look:** Reads as designed (or: Still reads as AI: <tells left>)

### Fixed
Grouped by skill, one line each with file:line, as each skill's own format.

### Left as is (with reason)
- ...

### Next three fixes
1. +4 · Design · Replace the stock hero photo with the real product
2. +3 · Accessibility · Add captions to the hero video
3. +2 · Copy · Rewrite the three FAQ answers that start with "Great question"

Report card: .ui-review/report.html
```
