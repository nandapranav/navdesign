# QA Checklist

Run before saying a page is done. Mark each item pass, fail (then fix), or not verified (then report it).

## 1. Automated
- [ ] `python3 scripts/audit.py <path>` reports no errors; warnings reviewed.
- [ ] Console is free of errors and warnings in the browser.
- [ ] Links and assets resolve (no 404s in the network panel).

## 2. Visual (look at screenshots at 390, 768, 1440)
- [ ] First screen communicates what this is and what to do next within 5 seconds.
- [ ] One clear focal point per section; hierarchy readable when squinting.
- [ ] Consistent spacing rhythm, alignment, radius, and icon style.
- [ ] No text overlapping, clipped, or touching container edges; no horizontal scroll.
- [ ] Images sharp, cropped well, consistent treatment; text over images is legible.
- [ ] Header at 390px: logo and nav CTA each stay on one line (`white-space: nowrap`, shorten the CTA label on mobile).
- [ ] Alignment holds at in-between widths (resize slowly from 320 to 1920).

## 3. Interaction
- [ ] Every link, button, and form control has hover, focus-visible, and active states.
- [ ] Tab through the whole page: order is logical, focus is always visible, nothing is trapped.
- [ ] Mobile menu opens, closes, and traps focus; Escape closes modals.
- [ ] Forms validate, show errors clearly, and preserve input.
- [ ] Sticky and fixed elements do not cover content or anchors (`scroll-margin-top`).

## 4. Accessibility
- [ ] Text contrast: 4.5:1 body, 3:1 large text and UI components.
- [ ] One `<h1>`, headings in order, landmarks (`header`, `nav`, `main`, `footer`).
- [ ] Alt text on informative images, `alt=""` on decorative ones.
- [ ] Inputs have labels; buttons and links have discernible names.
- [ ] `prefers-reduced-motion` removes non-essential motion.
- [ ] Zoom to 200% and the layout still works. Text resizes with the browser.
- [ ] Information is not conveyed by color alone.

## 5. Performance
- [ ] Hero image is optimized (WebP/AVIF), has width and height, and `fetchpriority="high"`; others lazy-load.
- [ ] Fonts limited to what is used; `font-display: swap`.
- [ ] No layout shift when images and fonts load.
- [ ] No large unused libraries; animation uses transform and opacity.
- [ ] Total JS for a marketing page is small and deferred.

## 6. Content and metadata
- [ ] No lorem ipsum, no placeholder labels left like "Button" or "Feature 1".
- [ ] Spelling, punctuation, and consistent capitalization.
- [ ] `<title>`, meta description, Open Graph tags, favicon, `lang` attribute present.
- [ ] Legal links (privacy, terms, cookies) where the site collects data.

## 7. Delivery note
Summarize in the final reply:
1. The design spec used (direction, type, palette, spacing, motion).
2. What was built and where the files are.
3. What was verified and how (audit, viewports, keyboard pass).
4. What was not verified or is placeholder content.
