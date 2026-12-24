# Scoring out of 100

For a complete design or a scored audit. Every score rests on an observation.

| Criterion | Points | Full marks require |
|---|---:|---|
| Art direction | 20 | Clear intent, specific to the subject, held throughout |
| Originality | 15 | A signature element; passes the swap test |
| UX/UI | 15 | Obvious main action, complete flows and states |
| Typography | 10 | Clear roles, comfortable reading, refined details |
| Composition | 10 | Immediate hierarchy, rhythm, alignment |
| Responsive | 10 | Composition rethought for mobile, no overflow |
| Accessibility | 10 | Contrast, keyboard, focus and structure checked |
| Technical quality | 10 | Maintainable, fast code, no console errors |

## Rules

- **Untested criterion**: write "not tested" and do not give a total out of 100. Give the subtotal of the tested criteria, for example "68/80, accessibility and responsive not tested".
- **Blocking issue**: the design cannot ship, whatever its score.
- **Below 85/100**: fix the two or three main causes, then reassess the updated render. Never raise a score without an observable change.
- After two passes without reaching 85, deliver the actual state and explain what is holding it back.

## Technical benchmarks

- Contrast: `scripts/contrast.py`.
- Overflow: run this in the browser console at each width. It lists elements whose content is wider than their box; scrollable areas and visually hidden text can be legitimate.

  ```js
  [...document.querySelectorAll('body, body *')]
    .filter(e => e.clientWidth && e.scrollWidth > e.clientWidth + 1)
  ```

- Core Web Vitals, "good" thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- Automated tools catch only part of accessibility problems: test with the keyboard too.

## Format

| Criterion | Score | Observation | Fix |
|---|---:|---|---|
| Typography | 7/10 | 110-character lines on desktop | `max-width: 65ch` on paragraphs |
