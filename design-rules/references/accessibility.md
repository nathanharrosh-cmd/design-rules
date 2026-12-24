# Accessibility

Target: WCAG 2.2 AA. This is a working summary; the [official reference](https://www.w3.org/WAI/WCAG22/quickref/) prevails.

## See

- Contrast: 4.5:1 for text, 3:1 for large text and necessary component information.
- Information never depends on color, shape, position or sound alone.
- Text can grow to 200%; content reflows at 320 px wide.
- Useful images have alternative text describing their purpose; decorative ones have `alt=""`.
- Complex charts have a text summary and accessible data.
- Hover or focus content can be dismissed, hovered and stays until it is no longer needed.

## Act

- Everything works with the keyboard, in a logical order, without a trap.
- Focus is always visible and not entirely hidden by a sticky element.
- A skip link gives access to the main content.
- Targets of at least 24 × 24 px or sufficiently spaced, with exceptions; 44 × 44 for comfort.
- Any dragging action has an alternative with simple clicks or taps.
- Any path-based or multi-finger gesture has a single-pointer alternative.
- Time limits can be extended, except in exceptional cases.

## Understand

- Page language declared; explicit page title.
- Labels, instructions and errors in text, tied to their field.
- Consistent navigation, component names and help location from page to page.
- No context change on focus or on simple input without warning.
- Do not ask again for information already given in the same process.
- Sign-in without a memory test: allow password managers and pasting.
- Legal, financial or important data can be checked, corrected or cancelled.

## Move

- Nothing flashes more than three times per second.
- Anything moving automatically for more than 5 seconds alongside other content can be paused.
- Respect `prefers-reduced-motion`.

## Structure

- Semantic HTML first: `header`, `nav`, `main`, `button`, `label`, ordered headings, lists, tables with headers.
- ARIA complements HTML; bad ARIA is worse than none.
- Announce dynamic changes with a live region, without excess.
- After a page or dialog change in an app, place focus in a logical spot.

## Test

1. Keyboard only, complete flow.
2. 200% zoom, then 320 px wide.
3. Automated tool (axe, Lighthouse), knowing it detects only part of the issues.
4. Screen reader: VoiceOver with Safari, NVDA with Firefox or Chrome.
5. Reduced motion, forced colors, enlarged text.
6. People with disabilities, when the project allows it.

Never write "WCAG compliant" without a full audit. Say what was tested.
