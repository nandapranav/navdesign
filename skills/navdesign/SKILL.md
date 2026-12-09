---
name: navdesign
description: Use when designing, building, redesigning, restyling, polishing or reviewing any website, landing page, marketing site, portfolio, web app UI, dashboard or HTML/CSS/React/Next/Vue/Svelte/Astro/Tailwind front end, or when a page looks generic, templated, cluttered, "AI-made" or unfinished.
---

# NavDesign

Design websites like a senior product designer who also ships code. Every page gets a point of view, one coherent system, real content, and a verified result in a browser.

**Core principle:** decide the design before writing the code, then check the rendered result before saying it is done.

## The Loop (follow in order)

The goal is a page people remember: sharp fundamentals plus one moment that makes visitors stop scrolling.

1. **Brief** — Pin down audience, the one action the page must drive, brand personality, and constraints (stack, existing brand, deadline). If the user gave little, infer sensible answers and state them in two lines; ask only if a wrong guess would waste the whole build.
2. **Direction** — Pick ONE named aesthetic direction from `references/directions.md` (or define a custom one) and commit. Write a 5-line design spec: direction, type pair, palette (with roles), spacing unit, motion rule. Show it before building.
3. **Structure** — Draft the section list with one job per section and the headline of each. Content first: real copy, real numbers, real names. Read `references/content-and-copy.md`.
4. **System** — Define tokens (CSS variables): colors, type scale, spacing scale, radius, shadow, easing. Read `references/typography-color.md` and `references/layout-spacing.md`. Nothing downstream uses a raw value.
5. **Build** — Semantic HTML, mobile-first, tokens only. Read `references/components-and-motion.md` for components, states, and animation.
6. **Wow** — Unless the user wants a quiet, minimal page, add ONE signature visual and ONE signature transition from `references/wow.md` (shader backdrop, scroll-driven story, View Transitions, kinetic type, 3D tilt). Content must still work without them, and reduced motion must get a static equivalent.
7. **Verify** — Render it. Run `python3 scripts/audit.py <file-or-dir>`, then look at it at 390px, 768px and 1440px in a browser or screenshot tool. Work through `references/qa-checklist.md`. Fix, re-render, repeat.
8. **Report** — Say what was built, the design spec used, and anything you could not verify.

Skip steps only for trivial edits (a color tweak, a padding fix). For those, still follow the system already in the project.

## Non-Negotiables

- **One hero idea per page.** A single dominant element above the fold, one primary call to action, one clear headline of 12 words or fewer.
- **One system.** Two typefaces maximum, one accent color, one radius family, one spacing scale. Consistency beats cleverness.
- **Hierarchy through contrast.** Size, weight and color carry importance. If everything is bold, nothing is.
- **Real content.** No lorem ipsum, no "Feature One", no stock-gradient blobs standing in for a product. Write specific copy; invent plausible, labeled placeholder data when real data is missing.
- **Every interactive element has all states:** default, hover, focus-visible, active, disabled, loading, and error where relevant.
- **Accessible by default:** body text contrast 4.5:1 or better, visible focus rings, alt text, labelled inputs, semantic landmarks, `prefers-reduced-motion` respected, tap targets 44px or larger.
- **Responsive by construction:** fluid type with `clamp()`, layouts that reflow with grid/flex, no horizontal scroll at 320px.
- **Fast:** responsive and lazy-loaded images with explicit dimensions, system or self-hosted font with `font-display: swap`, no layout shift, minimal JavaScript.

## Anti-Slop Rules

These patterns mark a page as generic. Avoid them unless the brief demands one, and then do it with intent.

| Generic default | Do this instead |
|---|---|
| Purple-to-blue gradient hero on white | A palette derived from the brand or subject; gradients only with purpose |
| Inter/Roboto/system font everywhere with no hierarchy | A deliberate pair with a display face for headlines and strong scale contrast |
| Three identical icon-cards under the hero | Vary the module: a bento grid, a split row, a numbered process, a product shot |
| Centered everything | Anchor to an asymmetric grid; align to a left edge; use whitespace as structure |
| "Revolutionize your workflow" copy | Concrete claim, number or outcome the visitor can verify |
| Emoji or clip-art as icons | One consistent icon set (Lucide, Phosphor) or none |
| Glassmorphism and glow on everything | One surface treatment, used sparingly, with enough contrast |
| Fake testimonials with stock faces | Real or clearly marked sample quotes with role and company |
| Walls of equal-weight cards | Group, order and size by importance; one featured item |
| Motion on every element | One orchestrated entrance, one signature spectacle, then purposeful micro-interactions |

## Quick Reference

| Need | Use |
|---|---|
| Type scale | Ratio 1.25 (dense UI) to 1.333 (editorial); body 16–18px, line-height 1.5–1.7; headings 1.05–1.2 |
| Measure | 55–75 characters per line for prose |
| Spacing | 4px base, scale 4/8/12/16/24/32/48/64/96/128; section padding 64–128px |
| Color | 60% neutral, 30% secondary surface, 10% accent; neutrals tinted toward the brand hue |
| Radius | Pick one: 0 (sharp), 6–8 (soft), 16+ (friendly), full (pill) and stay with it |
| Motion | 150–250ms for UI feedback, 400–700ms for entrances; ease-out for enter, ease-in for exit |
| Breakpoints | 480 / 768 / 1024 / 1280; design mobile first |
| Container | max-width 1120–1280px with 16–32px side gutters |

## Choosing the Stack

- Static or marketing page with no framework in the project: one `index.html` plus CSS, optional vanilla JS. Zero build step.
- Existing React/Next/Vue/Svelte/Astro/Tailwind project: match its conventions, components and tokens; extend rather than replace.
- Greenfield app UI: Vite or Next.js with Tailwind, or plain CSS with variables, whichever the user prefers.
- Prefer CSS over JavaScript for layout, animation, and state (`:has()`, container queries, scroll-driven animation, `<details>`, `dialog`).

## Red Flags: stop and fix

- You are about to write code before stating a design direction.
- You are reaching for a gradient, a card grid, or a centered hero by reflex.
- A hex color appears in a component instead of a token.
- You have not looked at the rendered page.
- You are about to say "done" without running the audit and checking mobile.

## Reference Files

Load only what the current step needs.

- `references/directions.md` — 10 named aesthetic directions with palettes, type pairs and signature moves
- `references/typography-color.md` — type scales, font pairs, color systems, contrast
- `references/layout-spacing.md` — grids, rhythm, section patterns, responsive rules
- `references/components-and-motion.md` — nav, hero, buttons, forms, cards, footers, states, animation
- `references/content-and-copy.md` — page structure by site type, headline and CTA writing
- `references/wow.md` — signature transitions and visuals (View Transitions, scroll-driven animation, WebGL shader, magnetic cursor, 3D tilt, kinetic type) with performance guardrails
- `references/qa-checklist.md` — the verification pass before delivery
- `scripts/audit.py` — static HTML audit for accessibility, SEO and structure problems (run with `python3`)
