<img src="assets/banner.svg" alt="Claude UI skills: make it look and read like a person made it" width="100%">

# Claude UI skills

Claude builds front-ends fast, and you can usually tell. There's a purple glow behind the hero, a pulsing "Live" dot that isn't live, a button that says "Submit" and a headline promising to unlock seamless productivity.

This repo has two Claude Code skills that catch those things and fix them:

| Skill | Looks at | Rules |
| --- | --- | --- |
| [`ui-polish`](skills/ui-polish/SKILL.md) | How it looks and moves: motion, colour, type, spacing, layout | 7 sections |
| [`ui-copy`](skills/ui-copy/SKILL.md) | What it says: headlines, buttons, forms, errors, empty states, tone | 10 sections |

Each skill reads the code, lists every problem with its file and line, applies the fixes and reports back in a short list. Run them together for a full review, or use them as the house rules when Claude builds something new.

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

## Install

**As a plugin.** Run these inside Claude Code:

```
/plugin marketplace add ChristianCato/claude-ui-skills
/plugin install ui-skills@claude-ui-skills
```

**By hand.** Copy the two folders into your personal skills folder so they work in every project:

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

> Build a settings screen for the dashboard

Or call them directly with `/ui-polish` and `/ui-copy`.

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

Each skill is one Markdown file. Every rule is a default, and the skills tell Claude it can break one when there's a clear reason. If your team has its own spacing scale, banned words or tone of voice, edit [`skills/ui-polish/SKILL.md`](skills/ui-polish/SKILL.md) or [`skills/ui-copy/SKILL.md`](skills/ui-copy/SKILL.md) and the next review follows your rules.

```
claude-ui-skills/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   ├── ui-polish/SKILL.md
│   └── ui-copy/SKILL.md
└── assets/            images for this page
```

---

Made by [Christian Cato](https://github.com/ChristianCato). Issues and pull requests are welcome.
