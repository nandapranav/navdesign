# Layout and Spacing

## Spacing tokens
```css
:root {
  --space-1: .25rem; --space-2: .5rem;  --space-3: .75rem; --space-4: 1rem;
  --space-6: 1.5rem; --space-8: 2rem;   --space-12: 3rem;  --space-16: 4rem;
  --space-24: 6rem;  --space-32: 8rem;
  --radius: 12px;
  --container: min(1200px, 100% - 2rem);
}
.container { width: var(--container); margin-inline: auto; }
section { padding-block: clamp(4rem, 8vw, 8rem); }
```

**Rhythm rules**
- Space inside a group is smaller than space between groups (proximity). Heading-to-body gap about half of body-to-next-block gap.
- Section padding is consistent across the page; vary background tone, not padding, to separate sections.
- Align everything to a shared left edge. Break the grid on purpose, once, for emphasis.
- Use `gap` in grid/flex instead of margins on children.

## Grid patterns
- **12-column** for editorial and marketing: `grid-template-columns: repeat(12, 1fr)`; span content 7/5, 8/4, or 6/6.
- **Auto-fit cards:** `repeat(auto-fit, minmax(min(100%, 280px), 1fr))` reflows without breakpoints.
- **Bento:** a grid of mixed spans (2x1, 1x2, 1x1) with one featured tile; keep gaps equal and radius identical.
- **Sidebar layout:** `grid-template-columns: minmax(0, 1fr) 320px` collapsing to one column under 900px.
- **Sticky split:** left column sticks (`position: sticky; top: 6rem`) while right column scrolls, for feature walkthroughs.
- Use `minmax(0, 1fr)` to stop long content from blowing out columns.

## Page section patterns (pick, don't stack everything)
1. **Hero** — headline, subhead, primary and secondary CTA, proof (logo row, rating, user count), one strong visual.
2. **Proof strip** — customer logos or one hard metric.
3. **Problem → solution** — two short blocks, contrast between old and new.
4. **Features** — max 3–6, each with a benefit headline and visual; vary layout between rows.
5. **How it works** — 3 numbered steps.
6. **Showcase / case study** — screenshot or result with a number.
7. **Testimonials** — 1–3, with names, roles, photos where real.
8. **Pricing** — 2–4 tiers, highlight one, show what's included, FAQ nearby.
9. **FAQ** — 5–8 questions that address objections, built on `<details>`.
10. **Final CTA** — restate the offer with the same primary button.
11. **Footer** — nav groups, legal, contact, social.

## Responsive rules
- Design at 390px first. Single column, thumb-reachable primary action, 16px minimum input font size (prevents iOS zoom).
- Navigation: collapse to a menu under 768px; keep the primary CTA visible.
- Reduce hero headline by fluid type, not by truncation.
- Images: `max-width: 100%; height: auto`, `aspect-ratio` set, `srcset` and `sizes` for photos, `loading="lazy"` below the fold, `fetchpriority="high"` for the hero image.
- Tables: wrap in a scroll container or restructure as stacked cards on mobile.
- Use container queries (`container-type: inline-size`) for reusable components.
- Test 320px, 390px, 768px, 1024px, 1440px, and 1920px.
- Respect safe areas on mobile: `padding-bottom: env(safe-area-inset-bottom)` for fixed bars. Use `100dvh`, not `100vh`.

## Imagery
- Use real photography, product screenshots, or purposeful illustration. Crop tightly, use consistent aspect ratios and one treatment (duotone, grain, rounded mask).
- If no assets exist, use CSS-built or SVG visuals (grids, shapes, mock UI built from HTML) rather than gray placeholder boxes or random stock-like gradients.
- Every informative image has descriptive alt text; decorative images use `alt=""`.
