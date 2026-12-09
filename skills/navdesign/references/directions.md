# Design Directions

Pick one. Commit to all of it: palette, type, shape, motion, imagery. Mixing directions produces mush. Font suggestions are all on Google Fonts or Fontshare unless noted.

## 1. Editorial Minimal
- **Feel:** calm, confident, magazine-like. Great for studios, writers, consultancies.
- **Palette:** warm off-white `#FAF8F4`, ink `#14130F`, one muted accent (terracotta `#C2562B` or forest `#2F5D4A`).
- **Type:** display serif (Fraunces, Playfair Display, Instrument Serif) + clean sans (Inter Tight, Geist). Large headlines, small caps labels.
- **Shape:** hairline rules, 0–4px radius, generous margins, asymmetric 12-column grid.
- **Motion:** slow fades and line reveals only.

## 2. Swiss / International
- **Feel:** rational, precise, typographic. Great for agencies, tools, architecture.
- **Palette:** white, black, one saturated signal color (red `#E63312`, blue `#0033FF`).
- **Type:** Helvetica-like grotesque (Inter, Neue Montreal alt: General Sans, Archivo) in 2–3 weights. Huge numerals.
- **Shape:** strict grid, flush-left ragged-right, thick rules, no shadows.
- **Motion:** snappy, linear or ease-out, minimal.

## 3. Neo-Brutalist
- **Feel:** loud, playful, honest. Great for creators, indie products, youth brands.
- **Palette:** cream `#FFF8E7`, black, 2–3 bold flats (yellow `#FFD60A`, pink `#FF6FB5`, blue `#4D7CFE`).
- **Type:** heavy grotesque or mono (Space Grotesk, Archivo Black, JetBrains Mono).
- **Shape:** 2–3px black borders, hard offset shadows (`6px 6px 0 #000`), 0–8px radius, slight rotations.
- **Motion:** shadow shifts on hover, bouncy easing.

## 4. Dark Technical
- **Feel:** precise, fast, engineered. Great for developer tools, infrastructure, AI products.
- **Palette:** near-black `#0B0C0E`, surfaces `#14161A`/`#1C1F24`, text `#E8EAED`/`#9AA0A6`, accent electric (lime `#B6FF3B`, cyan `#3DD6F5`, violet `#8B7CFF`).
- **Type:** Geist or Inter + Geist Mono / JetBrains Mono for data and labels.
- **Shape:** 1px borders at 8–12% white, 8–12px radius, subtle radial glow behind hero only, real product UI screenshots.
- **Motion:** tight, 150–250ms, number tickers, terminal typing, border-beam on one card.

## 5. Soft Friendly SaaS
- **Feel:** approachable, trustworthy, clear. Great for productivity, fintech, health.
- **Palette:** white and pale tint (`#F6F8FF`), deep navy text `#0F1B3D`, one friendly accent (indigo `#4F46E5`, teal `#0EA5A4`), soft secondary pastel.
- **Type:** rounded or humanist sans (Plus Jakarta Sans, DM Sans, Manrope).
- **Shape:** 14–20px radius, layered soft shadows, illustrated or product-led visuals.
- **Motion:** gentle rise-and-fade, springy buttons.

## 6. Luxury / Refined
- **Feel:** quiet, expensive, slow. Great for hospitality, fashion, jewelry, real estate.
- **Palette:** deep charcoal or ivory, muted metallic accent (brass `#B08D57`), imagery does the color work.
- **Type:** high-contrast serif (Cormorant Garamond, Bodoni Moda) + light wide-tracked sans for labels.
- **Shape:** full-bleed photography, thin rules, lots of space, no radius, no shadow.
- **Motion:** long, eased reveals; parallax on imagery, restrained.

## 7. Retro-Futurist / Y2K
- **Feel:** nostalgic, energetic, tactile. Great for music, events, consumer brands.
- **Palette:** chrome silver, hot magenta, acid green, deep purple; or sunset gradients used deliberately.
- **Type:** wide extended display (Unbounded, Syne), mono for details.
- **Shape:** pills, stickers, glossy buttons, grain overlay, marquee tickers.
- **Motion:** marquees, hover wobble, cursor effects.

## 8. Organic / Natural
- **Feel:** warm, human, grounded. Great for food, wellness, sustainability, craft.
- **Palette:** sand `#F1E9DA`, clay `#C97B54`, moss `#5B6B4A`, bark `#2B2118`.
- **Type:** soft serif (Young Serif, Fraunces soft) + humanist sans (Figtree, Nunito Sans).
- **Shape:** blob and arch masks, 24px+ radius, paper grain, hand-drawn accents.
- **Motion:** slow drifts, gentle scale on images.

## 9. Data-Dense Dashboard
- **Feel:** clear, scannable, utilitarian. Great for admin, analytics, internal tools.
- **Palette:** neutral gray scale, one brand accent, semantic green/amber/red used only for status.
- **Type:** Inter or IBM Plex Sans with tabular numerals (`font-variant-numeric: tabular-nums`).
- **Shape:** 6px radius, 1px borders, compact 8px rhythm, sticky headers, keyboard shortcuts.
- **Motion:** almost none; skeleton loaders and instant feedback.

## 10. Bold Maximalist Editorial
- **Feel:** oversized, kinetic, poster-like. Great for portfolios, culture, launches.
- **Palette:** two or three high-chroma colors on black or white, hard color blocking.
- **Type:** gigantic display (Anton, Bricolage Grotesque, Clash Display) at 12–20vw, tight tracking.
- **Shape:** full-viewport sections, sticky stacking cards, big cropped imagery, marquee text.
- **Motion:** scroll-linked transforms, text splitting, magnetic cursor, but with `prefers-reduced-motion` fallback.

## Custom direction template

If none fits, define:
```
Direction:  <two-word name + one-line feeling>
Palette:    bg / surface / text / muted / accent / accent-contrast
Type:       display + body + (mono), scale ratio
Shape:      radius, border, shadow, imagery style
Motion:     speed, easing, signature interaction
Avoid:      the one thing that would break it
```
