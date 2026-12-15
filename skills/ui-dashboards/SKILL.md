---
name: ui-dashboards
description: Design dashboards, reports and internal tools built with Claude so the important number is obvious in five seconds and the page feels designed, not generated. Covers starting from the questions, layout and hierarchy, KPI tiles, choosing the right chart, colour that highlights instead of decorates, number formatting, chart titles that state the finding, filters, loading and empty states, motion and density. Use when building or reviewing a dashboard, report, KPI page, admin panel or internal tool, alongside ui-polish and the other ui- skills.
---

# UI dashboards

A dashboard is good when someone can glance at it and know whether things are fine, and if they aren't, where to look. Most generated dashboards are a grid of identical cards with a chart in each and no point of view. Every rule below is a default; break one only with a clear reason.

There's a working example in [`example.html`](example.html): a recruitment campaign dashboard built to these rules. Read it before building one, and copy its structure.

## How to use this skill

**Building a new dashboard:**
1. **Write down the three to five questions it answers** before any layout. ("Are we on track for applications this month?", "Which channel is cheapest per hire?", "What changed since last week?") Every element on the page answers one of them. Anything that doesn't is cut or moved to a detail page.
2. Lay it out top to bottom as summary, then trend, then breakdown, then detail (section 2).
3. Pick each chart from the table in section 4, not by habit.
4. Run ui-polish, ui-responsive and ui-speed over the result.

**Reviewing an existing one:** go through the sections in order, note each problem with file/line, fix it, and report in the format at the end.

---

## 1. Start from the questions

- **One dashboard, one audience, one job.** A client report and an internal ops board are different dashboards even if they share data.
- **Name the comparison for every number.** A number alone means nothing. Compare it to last period, a target, or the same period last year, and say which.
- **Lead with the answer.** If the main question is "are we on track?", the first thing on the page says yes or no.

## 2. Layout and hierarchy

- **Summary, trend, breakdown, detail,** from top to bottom. KPI tiles first, then the main trend chart, then breakdowns by channel/region/campaign, then the full table.
- **The most important thing is top left** and largest. Give it two or three times the space of anything else. A grid of equal tiles says nothing is more important than anything else.
- **Group related things** and separate groups with space, not borders around every card (ui-polish section 1).
- **Align to a 12-column grid** with consistent gutters. Tiles in one row share a height.
- **Density is fine** for tools used every day. Leave the air for marketing pages; experts want more on screen, as long as the hierarchy is clear.
- **Real app proportions:** sidebar 240–280px, content capped around 1440–1600, top bar 56–64. Never shrink an app into a narrow centred column. Only add a sidebar past about seven destinations.
- **One main chart is clearly the biggest thing:** at least two thirds of the width, 280–360 tall. Other blocks are smaller and a different kind (ranked list with thin bars, short table), never a second chart the same size.

## 3. KPI tiles

Each tile has, in this order of size:
1. **The number,** large, with units ("£4.2m", "1,284", "38 days").
2. **The change,** with direction and colour ("▲ 18% vs last month"), where colour follows meaning (cost going down is good, so it's green even though the arrow points down).
3. **A label in plain words** ("Applications this month", not "Apps MTD").
4. **Optionally a sparkline** of the last 12 periods, no axes, the last point marked.

Four to six tiles at most. More than that and none of them stand out.

## 4. Choosing the chart

| You want to show | Use | Avoid |
| --- | --- | --- |
| A change over time | Line chart (area if one series and volume matters) | Bars for long time series, pies |
| Compare categories | Horizontal bar chart, sorted by value | Vertical bars with rotated labels, pies over 3 slices |
| Part of a whole, few parts | Single stacked bar, or a donut with ≤ 3 segments and the key number in the middle | 3D, exploded pies, 8-slice donuts |
| A funnel (impressions → clicks → applications → hires) | Horizontal funnel bars with the conversion rate between each step | Decorative funnel shapes where width isn't proportional |
| Progress to a target | Bullet chart or a progress bar with the target marked | Gauges and speedometers |
| Exact values people will look up | A table | Charts with every value labelled |
| Two measures with different units | Two small charts side by side | Dual-axis charts, which almost always mislead |

- **Bars start at zero.** Lines don't have to.
- **No 3D, no shadows on data, no gradients in bars.**

## 5. Colour

- **Grey for context, one colour for what matters.** Highlight this period, the selected campaign or the series the title talks about. Everything else is a neutral.
- **The same thing is the same colour everywhere.** If Indeed is teal on one chart, it's teal on all of them.
- **A categorical palette of six to eight distinct colours at most,** checked for colour blindness. Past that, group the rest into "Other".
- **Reserve red and green for good and bad,** and never rely on them alone (pair with ▲ ▼ and text).
- **Charts follow the page palette.** Don't drop the charting library's default rainbow onto a carefully designed page.

## 6. Numbers

- **`font-variant-numeric: tabular-nums`** on every number that sits in a column or changes, so digits line up and counters don't wobble.
- **Right-align numbers** in tables, left-align text.
- **Round for reading:** "£4.2m", "18%", "1,284". Full precision lives in the tooltip and the export.
- **Consistent units and decimals** within a column and across tiles.
- **Currency and period always visible:** "£ per applicant, last 30 days".

## 7. Titles and labels

- **Chart titles state the finding:** "Cost per applicant fell 18% after the May refresh", not "CPA by month". A subtitle says what's plotted.
- **Label lines directly** at their end instead of using a legend when there are four series or fewer.
- **Faint gridlines or none.** Data is the darkest thing on the chart.
- **Annotate events on the timeline** (campaign launch, budget change, tracking fix) so a spike has an explanation.

## 8. Filters and interaction

- **Date range and main filters at the top,** always visible, with sensible defaults (last 30 days, compared to the previous 30).
- **Show what's filtered** ("Showing: Leeds, Indeed, last 30 days" with a clear-all).
- **Tooltips give exact values** and the comparison. A vertical crosshair across all time charts at once makes comparisons easy.
- **Click to drill down** from a bar or row to its detail, and a way back.
- **Export** to CSV for anything in a table.
- **Remember settings** between visits.
- **Filter, tab and pagination state lives in the URL**, so a view can be shared and survives a refresh.

## 9. States

- **Loading:** skeletons shaped like the real tiles and charts, not one spinner for the whole page. Load tiles first.
- **Empty:** say why there's no data and what to do ("No applications yet for this campaign. Data appears about an hour after the first one."), never a blank chart with axes.
- **Error:** say which part failed and offer a retry; the rest of the dashboard still works.
- **Freshness:** "Updated 09:14" on the page, and a warning when data is older than expected.

## 10. Motion

The frequency-of-use rule from ui-polish matters most here: people open dashboards every day.
- **First load only:** numbers count up quickly (under 800 ms) and charts draw in once. It makes the page feel alive the first time.
- **Filter changes:** a quick crossfade or morph between values (150 to 250 ms). No re-running the full entrance.
- **Hover:** instant. Tooltips appear with no delay.
- **Live data:** a value that changes gets a brief highlight, not a bounce.

## 11. Dark mode and density

- **Dark mode is common for ops dashboards.** Elevation by lighter surfaces, not shadows; lower the chroma of chart colours so they don't glow.
- **A compact mode** (tighter rows, smaller tiles) for power users is often more valuable than any new chart.

---

## Review output format

```
## UI dashboards review: <dashboard>

### Questions it answers
1. Are we on track for applications this month?
2. Which channel has the lowest cost per hire?
3. What changed since last week?

### Fixed
- [Hierarchy] Applications tile now spans 2 columns with target progress (Overview.tsx:22)
- [Chart] Channel pie (9 slices) → sorted horizontal bar (ChannelChart.tsx:8)
- [Titles] "CPA by month" → "Cost per applicant fell 18% after the May refresh" (Trend.tsx:31)

### Left as is (with reason)
- Dual axis on the spend chart: the client asked for it; added a note explaining both scales.

### Worth considering
- A weekly email of the top three tiles; most people only need those.
```

---
Some rules adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0, changes made) and [Hallmark](https://github.com/Nutlope/hallmark) by Nutlope (MIT).
