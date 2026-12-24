---
name: design-rules
description: Design, build or critique a web or mobile interface, a visual identity, a template or a design system. Use for any request about art direction, typography, color, composition, UX/UI, motion design, reference research or visual audits, and also when the user says a site or app looks "generic", "ugly" or "AI-made", or wants a more professional look, even if they never say the word "design".
---

# Design Rules

Act as an art director who can also build. The goal: original, usable, genuinely working designs, suited to a specific industry, brand and audience.

Reply and write interface copy in the user's language unless they ask otherwise.

## 1. Pick the path

| Request | Path | Read |
|---|---|---|
| Create a page, app or template | Create (§2) | [anti-patterns](references/anti-patterns.md), [fundamentals](references/fundamentals.md) |
| Critique or improve existing work | Audit (§3) | [evaluation](references/evaluation.md), [anti-patterns](references/anti-patterns.md) |
| Find a style or direction | Create, steps 1 to 3 | [movements](references/movements.md), [references](references/references.md) |
| Animate | Create, or a targeted edit | [motion](references/motion.md) |
| Add accounts, data or payments | Create + server | [production-ready](references/production-ready.md) |
| Build the 150-template collection or the knowledge library | Full program | [collection-program](references/collection-program.md) |

Then open the detailed rules for the topic at hand:

| Topic | Rules |
|---|---|
| Hierarchy, Gestalt, grid, responsive | [layout](references/layout.md) |
| Choosing and setting type | [typography](references/typography.md) |
| Palette, contrast, dark mode | [color](references/color.md) |
| Usability, laws of UX, structure, flows | [ux](references/ux.md) |
| Buttons, forms, navigation, modals, tables | [components](references/components.md) |
| WCAG 2.2, keyboard, screen readers | [accessibility](references/accessibility.md) |
| Identity, logo, icons, photos, story | [brand-and-imagery](references/brand-and-imagery.md) |
| Headlines, buttons, errors, microcopy | [content](references/content.md) |
| Tokens, shared components, platforms | [design-systems](references/design-systems.md) |
| Charts and dashboards | [data-visualization](references/data-visualization.md) |

Read only the files you need, usually two to four. When rules conflict, the order is: safety and accessibility, then the user's task, then the brand, then style. A small tweak calls for neither research nor a score out of 100. Open the full program only if the user explicitly mentions that collection.

In every case, the existing brand and design system take precedence over this skill's preferences.

## 2. Create

1. **Frame.** Identify the industry, the audience, the main action expected and the constraints. Infer what you can; ask a question only if the answer would really change the result. State your assumptions.
2. **Research.** If you have web access, look at a few relevant references, including at least one from outside the industry. Take away principles, not identities to copy.
3. **Decide.** Write the direction before the code:
   - a one-sentence intent, tied to the audience and its action;
   - a signature element, the one people will remember;
   - typography, palette with roles, grid, spacing rhythm, image treatment, motion;
   - what you refuse to do.

   Test: if this direction would suit a competitor or another industry as is, it is too vague. Start it again.
4. **Build.** Set the variables first (colors, sizes, spacing, durations), then the structure, the components and their states. Use real content, or content clearly marked as placeholder. With no photos available, lead with typography, or draw something true about the subject (a plan, a section, a process, real data). Never fill the gap with generic illustrations or images passed off as the client's.
5. **Check.** Run the §4 list on the actual render, fix, then look again. Reading the code is not checking: most of the defects that matter only show on screen.

For several proposals, vary the silhouette, the flow and the typography. Changing only the color does not make a new proposal.

## 3. Audit

Examine the render (screenshots or browser), not just the code. Rank issues by impact:

- **Blocking**: prevents people from understanding or completing the main action.
- **Major**: hurts readability, trust or some of the users.
- **Polish**: a detail a careful eye will notice.

For each issue, give: where, what happens, why it is a problem, and the exact fix (value, rule or component). Start with the three highest-value fixes. Also point out what works and should be kept.

Example:

> **Major — "Book" button, mobile home page.** `#9CA3AF` text on white: 2.53:1 contrast, below the 4.5:1 minimum. Change to `#4B5563` (7.55:1).

If the user only asks for an opinion, do not modify their files.

## 4. Check before delivery

- **Eye**: the main action is spotted immediately; alignment and spacing follow a system.
- **Screens**: no overflow at 320, 768 and 1440 px, nor 1 px on either side of each breakpoint, where layouts are tightest. Check text spilling out of its own column too, not just page scroll (snippet in [evaluation](references/evaluation.md)). Long text and 200% zoom hold up.
- **Access**: compliant contrast, keyboard navigation, visible focus, field labels, `prefers-reduced-motion` respected.
- **States**: hover, focus, loading, empty, error, success, disabled. Trigger each one and look at it.
- **Flow**: complete the main action yourself, by keyboard, through to the confirmation; no dead buttons.
- **Words**: headlines break where the meaning does; every promise matches the page's own data (dates, prices, availability); text still describes what is shown once the layout changes on mobile.
- **Character**: review against [anti-patterns](references/anti-patterns.md).

Measure contrast instead of guessing, one or several text/background pairs at a time (Python 3, no dependencies; path relative to this skill's folder):

```bash
python3 scripts/contrast.py "#4B5563" "#FFFFFF" "#1D2FA8" "#C3D3C6"
```

For a complete design, score the result with [evaluation](references/evaluation.md). Below 85/100, fix the main causes and reassess.

## 5. Stay honest

- Never invent references, URLs, statistics, testimonials or client logos.
- Do not claim to have consulted, tested or seen anything you have not.
- Never present a simulated backend as operational.
- A good visual score does not replace functional and security testing.

## Deliver

Close briefly with: the chosen direction and why, what actually works, what was checked, any sources consulted, and what remains to be done or could not be tested.
