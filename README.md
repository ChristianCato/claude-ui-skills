<img src="assets/banner.svg" alt="Claude UI skills: make it look and read like a person made it" width="100%">

<img src="assets/mascot.svg" alt="The UI designer: a navy app icon in a coral beret, holding a brush" width="150" align="right">

# <img src="assets/logo.svg" alt="" width="40" align="top"> Claude UI skills

Things built with Claude usually work, but they tend to look and read like Claude made them. There'd be a purple glow behind the hero, a pulsing "Live" dot on a page where nothing was live, a button that just said "Submit" and a headline about unlocking seamless productivity.

The same things kept needing fixing by hand, so they're written down here as instructions Claude follows before it shows you anything. They get a page to a baseline you'd be happy to put your name on, whether or not you're a designer. The parts that make it yours are still down to you.

**[See every demo live →](https://christiancato.github.io/claude-ui-skills/)**

## The skills

| | Skill | What it does |
| --- | --- | --- |
| **Start here** | [`ui-review`](skills/ui-review/SKILL.md) | Runs everything below in order, scores each area out of 100 before and after, and writes a report card with the next three fixes |
| Design | [`web-design`](skills/web-design/SKILL.md) | What a page is: one huge subject, a real material, three colours, type and images, and a library of working animated patterns |
| Design | [`ui-dashboards`](skills/ui-dashboards/SKILL.md) | Dashboards and reports where the important number is obvious in five seconds |
| Detail | [`ui-polish`](skills/ui-polish/SKILL.md) | How it looks and moves: motion, interaction laws, colour, type, spacing, layout and the AI tells |
| Words | [`ui-copy`](skills/ui-copy/SKILL.md) | What it says: headlines, buttons, forms, errors, empty states, tone |
| Checks | [`ui-responsive`](skills/ui-responsive/SKILL.md) | Phones as a first-class layout: thumbs, touch, viewport units, tables and charts on small screens |
| Checks | [`ui-accessibility`](skills/ui-accessibility/SKILL.md) | WCAG 2.2 AA: contrast, keyboard, focus, forms, motion and target sizes, plus a ten-minute manual check |
| Checks | [`ui-speed`](skills/ui-speed/SKILL.md) | Core Web Vitals measured with Lighthouse, then images, fonts, scripts and animation fixed, with the numbers before and after |

Each skill reads the code, lists every problem with its file and line, applies the fixes and reports back in a short list. They load on their own when a request fits. Load the design ones at the start so Claude builds to the rules, then run `/ui-review` before you share anything.

## Day to day

You don't have to name the skills; Claude picks them when a request fits. Some of the jobs they cover:

| When | Ask Claude | Runs |
| --- | --- | --- |
| Starting a landing page or microsite | "Design a landing page for the apprenticeship campaign." | `web-design`, then the checks |
| Building a dashboard or report | "Build a dashboard of spend and applications by channel." | `ui-dashboards` |
| A page looks like AI made it | "Make this look designed, not generated." | `ui-polish` |
| Writing or checking the words | "Rewrite the buttons, errors and headline so they sound like a person." | `ui-copy` |
| It breaks on a phone | "Fix this for phones." | `ui-responsive` |
| A public site, or a client asks about accessibility | "Check this meets WCAG 2.2 AA." | `ui-accessibility` |
| It feels slow | "Why is this slow? Get the Lighthouse score up." | `ui-speed` |
| Before you share anything | `/ui-review`, and send the report card | All of them |

## ui-review: one command, a score and a report card

<img src="assets/previews/report-card.png" alt="A UI review report card: overall score 92, Ship it, with six category scores showing before and after" width="100%">

`/ui-review` works out whether you're looking at a website or a dashboard, runs the design pass and then polish, copy, responsive, accessibility and speed, fixing as it goes. Every area is scored out of 100 before and after. Findings cost points by how much they hurt (a blocker is 15, a polish detail is 1), speed comes straight from Lighthouse, and the overall score is a weighted average.

The score is there to tell you where the next hour should go, so the report always ends with the three fixes that would add the most points. It also writes the HTML report card above into `.ui-review/report.html` and keeps a history, so you can see a page improve across reviews.

Before it re-scores, it gives one overall verdict on whether the page still looks AI-made: the `no-ai-tells` checks, a swap test (put a competitor's name in and see if the page still fits), and a fresh reviewer that sees only the screenshots. The report card shows **Reads as designed** or **Still reads as AI**, plus the tells that are left.

| Overall | Verdict |
| --- | --- |
| 90–100 | Ship it |
| 75–89 | Nearly there |
| 60–74 | Needs a pass |
| Below 60 | Not ready |

## web-design

<img src="assets/web-design-hero.svg" alt="A coffee hero with a huge copper can on a paper texture, next to its three colours and the 150 degree turn on the colour wheel that produced the accent" width="100%">

The checks fix a page once it exists. This decides what the page is before any code gets written. Claude has to commit to four things first:

- **A subject**, blown up past the edge of the frame. One person or one product, real, cropped with confidence.
- **A material** for the background, like paper, concrete or frosted glass, picked from the subject's world. Flat fills and smooth gradients are out.
- **Three colours.** A neutral and a colour, one dark and one light, for the background and the type. The accent comes from turning the colour at least 120° round the wheel, and it only goes on the subject, one word or the main button. The subject, texture and colour steps come from [a reel by @anthonyalxnder](https://www.instagram.com/reel/Df2ty9tSdaE/).
- **Patterns for each slot** from the demo library below (hero, navigation, sections, interactions, footer), plus a type pairing and one image treatment for the whole page.

### How it chooses

It starts from a brief that's built to stop builds looking the same. Claude writes down the facts and then names what an AI would make for this brief, which is banned from then on. It lists 6 to 10 real things from the client's world (their van livery, their materials, how their customers talk), and every major choice has to trace back to one of them. Then it sketches two directions that differ in kind, using a library of [15 page shapes](skills/web-design/layouts.md), [15 type pairings](skills/web-design/type.md) and [16 grounds](skills/web-design/grounds.md). It also checks both against a history of every build you've made, across all projects: a direction that shares more than two choices with any of the last five, or reuses something you've picked three times lately, gets redone. Claude scores the two directions, picks one with a reason tied to the brief and shows you before building.

[`choosing.md`](skills/web-design/choosing.md) then maps the site type (recruitment campaign, local service, SaaS, shop, portfolio, launch, venue, editorial, app screen or dashboard) to the skills that run, how much motion the page can carry and which effects suit it. Claude only opens the files those choices need.


The first time Claude was let loose on the library, every site came back with the same five patterns: whichever was listed first on each shelf. So choosing is now a process, not a glance:

1. **Inventory.** Before looking at any pattern, Claude writes down what the project actually has (one great product photo, thirty venue shots, real numbers, a strong statement, nothing at all), two words of personality, the page's one goal and whether the audience is on phones.
2. **Score every pattern.** [`catalogue.md`](skills/web-design/catalogue.md) says what each of the 34 needs, suits and should avoid. A pattern whose needs aren't met is out, however good it looks. The rest are scored on fit and the table goes in the plan, rejections included.
3. **Remember.** Choices go into a history file so the same picks don't repeat across projects.
4. **Test the top two.** For the hero and the signature moment, Claude builds both with the real content and opens them in [`compare.html`](skills/web-design/compare.html), a side-by-side view with synced scrolling at desktop and phone width. It judges them on five questions (clear in a second, readable throughout, says something about this brand, smooth, works with reduced motion) and brings you both with a recommendation.

### The demo library

My first version of this skill described each effect in a sentence, and what came back was flat: letters that sat there, blurs that didn't blur anything. So every pattern now has a working page, one HTML file each with no libraries, that Claude copies and adapts. There are 34 of them, plus the dashboard and the report card. These are recordings of one from each shelf.

<table>
<tr>
<td width="50%"><img src="assets/heroes/media-zoom-out.webp" alt="A full-screen photo of Skye shrinks into a rounded card as the headline slides in"><br><b>Heroes.</b> A subject that breaks the frame, kinetic type, a pinned product, a photo that zooms out into the layout, a split hero, dots that turn into a brain. <a href="https://christiancato.github.io/claude-ui-skills/skills/web-design/heroes/">All 8 →</a></td>
<td width="50%"><img src="assets/navigation/fullscreen-menu.webp" alt="A menu opens as a circle growing from the button, links rise in and photos follow the cursor"><br><b>Navigation.</b> Hide on scroll, a fullscreen menu, a gliding indicator, a bar that morphs into a pill. <a href="https://christiancato.github.io/claude-ui-skills/skills/web-design/navigation/">All 4 →</a></td>
</tr>
<tr>
<td><img src="assets/sections/stacking-cards.webp" alt="Course cards stick and stack, earlier ones shrinking and darkening"><br><b>Section transitions.</b> Colour that blends between sections, a sideways row, stacking cards, text that fills as you read, numbers that count up, plates that build into a stack. <a href="https://christiancato.github.io/claude-ui-skills/skills/web-design/sections/">All 8 →</a></td>
<td><img src="assets/interactions/card-expand.webp" alt="A project card expands into its full detail view and shrinks back"><br><b>Micro-interactions.</b> A magnetic button, save with a drawn tick, a card that expands, a counting preloader, popovers and toasts. <a href="https://christiancato.github.io/claude-ui-skills/skills/web-design/interactions/">All 5 →</a></td>
</tr>
<tr>
<td><img src="assets/footers/stretching-letters.webp" alt="Each letter of BORING stretches down to a different length on a spring"><br><b>Footers.</b> Frosted glass, background reveal, stretching letters, parallax, blurred logo, staircase, hover letters. <a href="https://christiancato.github.io/claude-ui-skills/skills/web-design/footers/">All 7 →</a></td>
<td>The footers come from <a href="https://www.instagram.com/reel/DgtEFA2ItQ-/">a reel by @kopp</a>, who collects them from live sites on <a href="https://www.details.so/inspo">Details</a>. Everything here is an original build of an idea, not a copy of anyone's site, and every brand in the demos is made up.</td>
</tr>
</table>

## ui-dashboards

<img src="assets/previews/dashboard.png" alt="A recruitment campaign dashboard: a dark summary saying on track, five KPI tiles, a trend chart with an annotation, channel bars with the cheapest highlighted" width="100%">

Most generated dashboards are a grid of identical cards with a chart in each and no point of view. This one starts from the three to five questions the dashboard answers and works down from there: the answer first, then four to six KPI tiles with a comparison each, then the trend, the breakdown and the detail. Chart titles state the finding ("Daily applications rose 39% after the ad refresh") rather than naming the chart, grey carries the context and one colour carries the point. The example above is [a working page](skills/ui-dashboards/example.html) where every number comes from one dataset, so the tiles, charts and table can't disagree.

## ui-polish

<img src="assets/polish-before-after.svg" alt="A cluttered pricing card with a glow, borders and a tiny button, next to a clean version with one large call to action" width="100%">

It starts with the giveaways (glows, borders on everything, redundant eyebrows, three identical cards with emoji icons), then works through the details that make an interface feel considered:

- Popovers open in 150 to 250 ms and close faster than they open
- List rows stagger about 50 ms apart
- Colours are defined in OKLCH so the shades step evenly
- Neutrals carry a slight tint instead of pure grey
- The inner radius equals the outer radius minus the padding
- Numbers in tables right-align with tabular figures

## ui-copy

<img src="assets/copy-before-after.svg" alt="Five strings rewritten: headline, button, error, empty state and confirmation" width="100%">

It cuts the hype words first ("seamless", "unlock", "elevate", "leverage" and about fifteen more), then the rhythm tells: balanced couplets, caption fragments, endings that sum up. Then it fixes what's left so every line helps someone do or decide something. Buttons say what happens, errors say how to fix it, empty states give you a way out, and confirmations name the outcome.

## The checks: responsive, accessibility, speed

These are the ones people skip because nothing looks wrong on a laptop.

- **ui-responsive** checks at 360, 390, 768, 1024, 1280 and 1440 px. Thumbs, 44 px targets, hover effects that need a tap equivalent, `svh` instead of `100vh`, and tables and charts that get simpler on a phone rather than smaller.
- **ui-accessibility** works to WCAG 2.2 AA, including the 2.2 additions people miss: focus not hidden under sticky headers, 24 px minimum targets, no re-entering information, and logins that allow paste. Automated tools catch about a third of problems, so it ends with a ten-minute manual check.
- **ui-speed** measures first with Lighthouse on a throttled phone, fixes the biggest win (usually a hero image or a third-party script), and measures again. It also covers keeping animation on `transform` and `opacity`, because a beautiful effect that stutters looks cheap.

## Install

**As a plugin.** Run these inside Claude Code:

```
/plugin marketplace add ChristianCato/claude-ui-skills
/plugin install ui-skills@claude-ui-skills
```

**By hand.** Copy the folders into your personal skills folder so they work in every project:

```bash
git clone https://github.com/ChristianCato/claude-ui-skills
cp -r claude-ui-skills/skills/* ~/.claude/skills/
```

On Windows the folder is `%USERPROFILE%\.claude\skills`. If you only want the skills in one project, copy them into that project's `.claude/skills` folder instead.

Restart Claude Code afterwards so it picks them up.

## Use

You don't have to name the skills. Claude loads them when a request fits:

> Design a landing page for my coffee roastery

> Build a dashboard for this campaign data

> Review the copy on the signup flow

Or call one by name, like `/web-design` or `/ui-polish`. For the whole set, scored, use `/ui-review`.

## Make them yours

To add a demo, drop its HTML file into the right shelf, add a row to `catalogue.md` and an entry to the gallery in `index.html`. Then run `node tools/record-preview.mjs <shelf>/<name>` to record its preview. Demos that need hovering, dragging or clicking to show what they do get a short script in that file; everything else gets a slow scroll.

Each skill is one Markdown file. Every rule is a default, and the skills tell Claude it can break one when there's a clear reason. If your team has its own spacing scale, banned words or tone of voice, edit the matching `SKILL.md` and the next review follows your rules.

```
claude-ui-skills/
├── skills/
│   ├── ui-review/          SKILL.md, report-template.html
│   ├── web-design/         SKILL.md, choosing.md, layouts.md, type.md, grounds.md, catalogue.md, scripts/history.py, compare.html, plus heroes/ navigation/ sections/ interactions/ footers/
│   ├── ui-dashboards/      SKILL.md, example.html
│   ├── ui-polish/          SKILL.md
│   ├── ui-copy/            SKILL.md
│   ├── ui-responsive/      SKILL.md
│   ├── ui-accessibility/   SKILL.md
│   └── ui-speed/           SKILL.md
├── tools/                  record-preview.mjs: records a demo's animated gallery preview (Chrome + ffmpeg)
├── index.html              the gallery at christiancato.github.io/claude-ui-skills
├── assets/                 images and recordings for this page
└── .claude-plugin/         plugin and marketplace manifests
```

---

If a rule here has made something worse for you, or you've spotted a tell that's missing, open an issue.

Some rules are adapted from [Hallmark](https://github.com/Nutlope/hallmark) (MIT) and [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0). The transitions list comes from [@jonahwest.ai](https://www.instagram.com/jonahwest.ai/).

[Christian Cato](https://github.com/ChristianCato). MIT licence, so use it however you like.
