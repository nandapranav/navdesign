# Typography and Color

## Type system

**Scale tokens (fluid):**
```css
:root {
  --step--1: clamp(0.83rem, 0.80rem + 0.15vw, 0.92rem);
  --step-0:  clamp(1.00rem, 0.95rem + 0.25vw, 1.13rem);
  --step-1:  clamp(1.25rem, 1.15rem + 0.50vw, 1.50rem);
  --step-2:  clamp(1.56rem, 1.38rem + 0.90vw, 2.00rem);
  --step-3:  clamp(1.95rem, 1.60rem + 1.75vw, 2.80rem);
  --step-4:  clamp(2.44rem, 1.80rem + 3.20vw, 4.00rem);
  --step-5:  clamp(3.05rem, 1.90rem + 5.75vw, 6.00rem);
}
```

**Rules**
- Headlines: line-height 1.0–1.15, letter-spacing -0.01 to -0.04em for large sizes, `text-wrap: balance`.
- Body: 16–18px minimum, line-height 1.5–1.7, `text-wrap: pretty`, max-width `65ch`.
- Labels and eyebrows: 12–14px, uppercase, letter-spacing 0.06–0.12em, weight 500–600.
- Use at most 3 weights. Use size and color contrast before reaching for bold.
- Numbers in tables and stats: `font-variant-numeric: tabular-nums`.
- Never center long paragraphs. Center only short headings and single lines.
- Load fonts with `<link rel="preconnect">` and `display=swap`, or self-host WOFF2. Limit to two families and 3–4 files.
- System fallback stack: `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`.

## Proven pairs

| Mood | Display | Body |
|---|---|---|
| Editorial | Fraunces / Instrument Serif | Inter Tight |
| Technical | Geist / Space Grotesk | Geist Mono for accents |
| Friendly | Plus Jakarta Sans | DM Sans |
| Luxury | Cormorant Garamond | Jost |
| Bold | Bricolage Grotesque / Anton | Manrope |
| Neutral | Inter (hero 600, tight tracking) | Inter |
| Warm | Young Serif | Figtree |

## Color system

Define with roles, not names:
```css
:root {
  --bg: #FAF8F4;          /* page */
  --surface: #FFFFFF;     /* cards, inputs */
  --surface-2: #F1EDE6;   /* subtle sections */
  --border: #E2DDD3;
  --text: #14130F;
  --text-muted: #5E5A50;  /* must hit 4.5:1 on --bg */
  --accent: #C2562B;
  --accent-contrast: #FFFFFF;
  --success: #1F8A4C; --warning: #B7791F; --danger: #C0392B;
}
```

**Rules**
- Tint neutrals toward the brand hue (add 2–6% saturation). Pure `#000` on pure `#FFF` feels harsh; use near-black and off-white.
- One accent. Use it for the primary action, links, key data, and focus rings. If it appears everywhere it signals nothing.
- Build hover and active states by shifting lightness 6–10%, not by picking new hues.
- Semantic colors only for status. Never rely on color alone: pair with icon or text.
- Dark mode is its own design: lower surface contrast, desaturate accents slightly, elevate with lighter surfaces instead of shadows. Support via `prefers-color-scheme` and variable overrides, plus `color-scheme: light dark`.
- Gradients: same-hue or analogous only, low angle, large and soft. Avoid rainbow, avoid default purple-to-blue.

## Contrast targets (WCAG 2.2)

| Element | Minimum |
|---|---|
| Body text | 4.5:1 |
| Large text (24px or 19px bold) | 3:1 |
| UI borders, icons, focus rings | 3:1 |
| Placeholder text | 4.5:1 (prefer visible labels instead) |

Check text over images by adding a scrim (`linear-gradient(to top, rgb(0 0 0 / .6), transparent)`) rather than guessing.
