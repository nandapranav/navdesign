# NavDesign

**Free, open-source website design skill and plugin for Claude Code and Claude.** Build better landing pages, portfolios, SaaS sites and web app UIs: less generic, more distinctive, accessible and fast.

**[Live demo →](https://nandapranav.github.io/navdesign/)** (the demo page was built with NavDesign itself)

A Claude skill that locks Claude in for designing and building websites. It replaces generic, templated output with a design-first workflow: pick a direction, define a system, write real copy, build, then verify in a browser.

## What you get

- **An 8-step loop** — brief, direction, structure, system, build, verify, report
- **10 aesthetic directions** — editorial, Swiss, neo-brutalist, dark technical, soft SaaS, luxury, retro-futurist, organic, data-dense, maximalist, each with palette, type pairs and signature moves
- **Design systems** — fluid type scale, color roles, spacing tokens, grid and section patterns
- **Wow module** — shader backdrops, scroll-driven storytelling, View Transitions, kinetic type, magnetic cursors, with performance and reduced-motion guardrails
- **Components and motion** — buttons, nav, forms, cards, states, reduced-motion-safe animation recipes
- **Copy guidance** — page structure by site type, headline and CTA formulas
- **Anti-slop table** — the generic patterns to avoid and what to do instead
- **QA checklist and audit script** — `scripts/audit.py` flags missing alt text, labels, viewport, headings, lorem ipsum, focus styles and more

## Install

### As a Claude Code plugin (recommended)

```
/plugin marketplace add nandapranav/navdesign
/plugin install navdesign@navdesign
```

### As a standalone skill

```bash
git clone https://github.com/nandapranav/navdesign.git
cp -r navdesign/skills/navdesign ~/.claude/skills/
```

Restart Claude Code. The skill activates automatically when you ask for a website, landing page, UI or redesign. You can also run it directly:

```
/navdesign landing page for a specialty coffee roaster
```

## Use the audit script on its own

```bash
python3 skills/navdesign/scripts/audit.py path/to/site
python3 skills/navdesign/scripts/audit.py index.html --strict
```

Requires Python 3 only; no dependencies.

## Layout

```
.claude-plugin/        plugin and marketplace manifests
commands/navdesign.md  /navdesign slash command
skills/navdesign/
  SKILL.md             the workflow and rules
  references/          directions, type and color, layout, components, copy, QA
  scripts/audit.py     static HTML audit
```

## License

MIT
