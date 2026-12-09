# Components and Motion

## Buttons
- One primary per view. Secondary is outline or ghost. Destructive is red and never the default focus.
- Minimum height 44px, horizontal padding at least 1.25em, label in sentence case with a verb ("Start free trial", not "Submit").
- States: hover (shift lightness, lift 1px or shift offset), `:focus-visible` (2px ring in accent with 2px offset), active (press down 1px), disabled (reduced contrast, `cursor: not-allowed`, `aria-disabled`), loading (spinner, keep width, `aria-busy`).
```css
.btn { min-height: 44px; padding: 0 1.25rem; border-radius: var(--radius);
  transition: transform .15s ease-out, background-color .15s, box-shadow .15s; }
.btn:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.btn:active { transform: translateY(1px); }
```

## Navigation
- Logo left, links center or right, one CTA far right. 5–7 links max.
- Sticky header with a subtle border or blur after scroll; keep height 56–72px.
- Mark the current page with `aria-current="page"`. Mobile menu is a real `button` with `aria-expanded`, traps focus, closes on Escape.
- Include a "Skip to content" link as the first focusable element.

## Hero
- Headline states the outcome; subhead states how, in under 25 words. CTA text is specific.
- Place proof next to the CTA. Make the visual show the product in use.
- Keep the hero within one viewport on desktop (`min-height: min(90dvh, 900px)`), with content visible without scrolling on mobile.

## Cards
- One border OR one shadow, not both stacked heavily. Consistent padding (24–32px), consistent radius.
- Whole card clickable only if it has one destination: use a stretched link (`a::after { inset: 0; position: absolute }`).
- Hover: translate -2px and deepen shadow, or border color shift. Never scale text.

## Forms
- Visible labels above inputs. Placeholders are examples, not labels.
- Input height 44–52px, 16px font, clear focus ring, inline validation on blur, error text below the field in red with an icon, linked via `aria-describedby`, `aria-invalid="true"`.
- Use correct `type`, `autocomplete`, `inputmode`, and `required`. One column unless fields are truly paired.
- Submit button states: idle, loading, success, error. Preserve user input on error.

## Tables and data
- Right-align numbers, left-align text, tabular numerals, sticky header, zebra or hairline rows, row hover, empty and loading states, sortable headers with `aria-sort`.

## Footer
- Brand and one-line description, 3–4 link groups, contact, legal, social. Quiet colors, smaller type, same grid as the page.

## Empty, loading, error states
Design them. Empty: icon or illustration, one sentence, one action. Loading: skeletons matching the final layout. Error: say what happened and what to do next.

## Motion

**Principles:** motion explains change and guides attention. It never blocks the user.

| Use | Duration | Easing |
|---|---|---|
| Hover, press, toggle | 120–200ms | `ease-out` |
| Dropdown, tooltip, modal in | 180–280ms | `cubic-bezier(.2,.8,.2,1)` |
| Section reveal | 500–800ms | `cubic-bezier(.16,1,.3,1)` |
| Exit | 60–70% of enter time | `ease-in` |

**Recipes**
```css
/* Orchestrated entrance: stagger with a custom property */
.reveal { opacity: 0; translate: 0 16px; animation: rise .7s cubic-bezier(.16,1,.3,1) forwards;
          animation-delay: calc(var(--i, 0) * 80ms); }
@keyframes rise { to { opacity: 1; translate: 0 0; } }

/* Scroll-triggered without JS where supported */
@supports (animation-timeline: view()) {
  .scroll-reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% cover 30%; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
- Animate `transform` and `opacity` only. Avoid animating `width`, `height`, `top`, `left`.
- One signature interaction per page (magnetic button, marquee, cursor follower, number ticker). Not five.
- Never autoplay sound. Autoplay video must be muted, looped, `playsinline`, and have a pause control if longer than 5 seconds.
- Content must be fully visible and usable if JavaScript or animation fails: hide with a class set by JS (`.js .reveal`), not by default CSS.

## Icons
One set, one stroke width, one size grid (16/20/24). Inline SVG with `aria-hidden="true"` when paired with text, or `role="img"` and a label when alone.
