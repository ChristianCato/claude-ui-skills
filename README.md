# Claude UI skills

Two Claude Code skills for making front-ends built with Claude look and read like a person made them.

- **ui-polish**: visual design. Motion, interaction laws, colour, typography, spacing, layout and the tells that make a page look generated.
- **ui-copy**: the words. Headlines, buttons, forms, errors, empty states, tone and AI-sounding phrasing.

Run them together for a full review, or use them as baseline rules when building something new.

## Install

As a plugin, inside Claude Code:

```
/plugin marketplace add ChristianCato/claude-ui-skills
/plugin install ui-skills@claude-ui-skills
```

Or copy the folders by hand into your personal skills folder:

```
git clone https://github.com/ChristianCato/claude-ui-skills
cp -r claude-ui-skills/skills/* ~/.claude/skills/
```

On Windows the folder is `%USERPROFILE%\.claude\skills`. Restart Claude Code after installing.

## Use

Ask Claude to "polish this page" or "review the copy", or call them directly with `/ui-polish` and `/ui-copy`.
