<img src="assets/banner.svg" alt="Claude UI skills: make it look and read like a person made it" width="100%">

# <img src="assets/logo.svg" alt="" width="40" align="top"> Claude UI skills

I build a lot of things with Claude. They work, but for a long time every one of them looked and read like Claude made it. There'd be a purple glow behind the hero, a pulsing "Live" dot on a page where nothing was live, a button that just said "Submit" and a headline about unlocking seamless productivity.

I kept fixing the same things by hand, so I wrote them down. These skills are that list, written as instructions Claude follows before it shows me anything. They get a page to a baseline I'm happy to put my name on. The parts that make it mine are still down to me.

| Skill | Looks at | Rules |
| --- | --- | --- |
| [`ui-polish`](skills/ui-polish/SKILL.md) | How it looks and moves: motion, colour, type, spacing, layout | 7 sections |
| [`ui-copy`](skills/ui-copy/SKILL.md) | What it says: headlines, buttons, forms, errors, empty states, tone | 10 sections |
| [`web-design`](skills/web-design/SKILL.md) | What the page is: one huge subject, a real material, three colours, a footer worth reaching | 4 sections |

Each skill reads the code, lists every problem with its file and line, applies the fixes and reports back in a short list. Run them before you share anything. You can also load them at the start, so Claude builds to the rules instead of fixing them afterwards.

## ui-polish

<img src="assets/polish-before-after.svg" alt="A cluttered pricing card with a glow, borders and a tiny button, next to a clean version with one large call to action" width="100%">

It starts with the giveaways (glows, borders on everything, redundant eyebrows), then works through the details that make an interface feel considered:

- Popovers open in 150 to 250 ms and close faster than they open
- List rows stagger about 50 ms apart
- Colours are defined in OKLCH so the shades step evenly
- Neutrals carry a slight tint instead of pure grey
- The inner radius equals the outer radius minus the padding
- Numbers in tables right-align with tabular figures
- Everything respects `prefers-reduced-motion`

<details>
<summary>All seven sections</summary>

1. Remove the AI tells
2. Interaction laws: Fitts, Hick, the Doherty threshold, frequency of use
3. Motion: feedback, timing, character, expressive extras
4. Colour: OKLCH, tinted neutrals, alpha borders, dark mode
5. Typography: alignment, weight, line-height, baselines, case
6. Spacing and layout: nested radii, button padding, layered shadows, `dvh`
7. Forms, copy and CTAs

</details>

## ui-copy

<img src="assets/copy-before-after.svg" alt="Five strings rewritten: headline, button, error, empty state and confirmation" width="100%">

It cuts the hype words first ("seamless", "unlock", "elevate", "leverage" and about fifteen more). Then it fixes what's left so every line helps someone do or decide something:

- Buttons say what happens: "Create account", not "Submit"
- A dialog titled "Delete project?" has a button that says "Delete project"
- Errors say what went wrong and how to fix it, without blaming anyone
- Every empty state tells you what goes there and gives you a way to fill it
- Confirmations name the outcome: "Invoice sent to Acme Ltd", not "Success!"
- It keeps to British or American spelling, whichever the project already uses

<details>
<summary>All ten sections</summary>

1. Remove the AI tells
2. Principles
3. Headlines and structure
4. Buttons and CTAs
5. Forms
6. Errors, warnings and validation
7. Confirmations and feedback
8. Empty states and onboarding
9. Navigation, labels and small text
10. Tone

</details>

## web-design

<img src="assets/web-design-hero.svg" alt="A coffee hero with a huge copper can on a paper texture, next to its three colours and the 150 degree turn on the colour wheel that produced the accent" width="100%">

The other two fix a page once it exists. This one decides what the page is before any code gets written. Claude has to commit to four things first:

- **A subject**, blown up past the edge of the frame. One person or one product, real, cropped with confidence.
- **A material** for the background, like paper, concrete or frosted glass, picked from the subject's world. Flat fills and smooth gradients are out.
- **Three colours.** A neutral and a colour, one dark and one light, for the background and the type. The accent comes from turning the colour at least 120° round the wheel, and it only goes on the subject, one word or the main button. The subject, texture and colour steps come from <a href="https://www.instagram.com/reel/Df2ty9tSdaE/">a reel by @anthonyalxnder</a>.
- **An ending.** One of seven footers, each built and working, which Claude copies and adapts instead of writing from a description.

<details>
<summary>All four sections</summary>

1. Make the subject huge
2. Physical textures over digital backgrounds
3. Pick three distinct colours
4. Give the page an ending: the footer

</details>

### Seven footers

My first version of this skill described each footer in a sentence, and what came back was flat: letters that sat there, blurs that didn't blur anything. So every pattern now has a working page in [`skills/web-design/footers`](skills/web-design/footers), one HTML file each with no libraries. These are recordings of them.

**[Scroll through them live →](https://christiancato.github.io/claude-ui-skills/skills/web-design/footers/)**

<table>
<tr>
<td width="50%"><img src="assets/footers/frosted-glass.gif" alt="Frosted-glass footer: an orange call-to-action button shrinks, then a frosted footer slides over it"><br><b>Frosted glass.</b> The call to action shrinks, then the footer slides over it.</td>
<td width="50%"><img src="assets/footers/background-reveal.gif" alt="Background-reveal footer: a forest photo fades in, the headline turns white and a dark footer rises"><br><b>Background reveal.</b> The photo fades in, the text turns white, the footer rises.</td>
</tr>
<tr>
<td><img src="assets/footers/stretching-letters.gif" alt="Stretching-letters footer: each letter of BORING stretches down to a different length"><br><b>Stretching letters.</b> Each letter stretches to its own length, on a spring.</td>
<td><img src="assets/footers/parallax-reveal.gif" alt="Parallax footer: a green footer comes out from under a green delivery truck"><br><b>Parallax reveal.</b> The footer comes out from under the truck.</td>
</tr>
<tr>
<td><img src="assets/footers/blurred-logo.gif" alt="Blurred-logo footer: a huge coral logo rises, half of it frosted by the footer"><br><b>Blurred logo.</b> The footer frosts the half of the logo it covers.</td>
<td><img src="assets/footers/staircase.gif" alt="Staircase footer: navy bars slide in from both sides and form steps"><br><b>Staircase.</b> Bars slide in from both sides and lock into steps.</td>
</tr>
<tr>
<td><img src="assets/footers/hover-letters.gif" alt="Hover-letters footer: each letter of ZENA opens into a photo under the cursor"><br><b>Hover letters.</b> Each letter opens into a photo under the cursor.</td>
<td>The seven patterns come from <a href="https://www.instagram.com/reel/DgtEFA2ItQ-/">a reel by @kopp</a>, who collects footers from live sites on <a href="https://www.details.so/inspo">Details</a>. These versions are my own builds of the idea, not copies of those sites.</td>
</tr>
</table>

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

> Polish the pricing page

> Review the copy on the signup flow

> Design a landing page for my coffee roastery

Or call them directly with `/web-design`, `/ui-polish` and `/ui-copy`.

A review comes back in this shape, so you can check every change:

```
## UI polish review: Pricing page

### Fixed
- [Motion] Dropdown 400ms → 200ms, exit 140ms (Menu.tsx:42)
- [Colour] Neutrals moved to blue-tinted OKLCH scale (globals.css:10)
- [AI tells] Removed glow blob behind hero card (Hero.tsx:18)

### Left as is (with reason)
- Hero has no parallax: page is mostly mobile traffic.

### Worth considering
- The plan names differ between the pricing page and checkout.
```

## Make them yours

Each skill is one Markdown file. Every rule is a default, and the skills tell Claude it can break one when there's a clear reason. If your team has its own spacing scale, banned words or tone of voice, edit the matching `SKILL.md` in `skills/` and the next review follows your rules.

```
claude-ui-skills/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   ├── web-design/SKILL.md
│   ├── ui-polish/SKILL.md
│   └── ui-copy/SKILL.md
└── assets/            images for this page
```

---

If a rule here has made something worse for you, or you've spotted a tell I've missed, open an issue. I'd rather know.

[Christian Cato](https://github.com/ChristianCato). MIT licence, so use it however you like.
