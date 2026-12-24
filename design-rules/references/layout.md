# Layout and composition

Rules marked WCAG are requirements. The others are defaults: break them on purpose, never by accident.

## Hierarchy

- Decide the order of importance before drawing: first, second, third. Everything else is support.
- Create hierarchy with size, weight, contrast, position, isolation and density. Two strong differences beat five weak ones.
- If everything is emphasized, nothing is. To raise one element, first try lowering its neighbors.
- Blur or squint test: the main message and the main action must survive.

## Gestalt

| Principle | Use it to |
|---|---|
| Proximity | Group a label with its field, a caption with its image |
| Similarity | Signal that elements have the same role |
| Common region | Group with a background or border when proximity is not enough |
| Continuity | Guide the eye along an edge, a line or a curve |
| Closure | Suggest a shape without drawing all of it |
| Figure-ground | Make clear what is in front and what can be acted on |
| Common fate | Show that elements moving together belong together |
| Prägnanz | Prefer the simplest shape that carries the meaning |

## Balance and tension

- Symmetry is stable and formal. Asymmetry is active: balance a large quiet area against a small dense one.
- White space is a material. Use it to isolate what matters, not as leftover room.
- Align optically when geometry looks wrong: round and pointed shapes need to overshoot, and a play triangle sits slightly right of center.
- Repetition builds rhythm; a deliberate break creates the accent.
- Let one element dominate. Two elements of equal weight compete.

## Proportion

- Use a consistent ratio for sizes and image formats (1:1, 4:5, 3:2, 16:9).
- The golden ratio and the rule of thirds are composition aids, not proof of quality.

## Grid

| Grid | Suited to |
|---|---|
| Single column | Reading, forms |
| Columns (often 12 on desktop, 4 on mobile) | Pages with varied content |
| Modular | Catalogs, dashboards, image series |
| Baseline | Dense editorial layouts |
| Free composition | Posters, campaigns, with a hidden structure |

- Choose the grid from the content, not the other way round.
- Nested radius: inner radius = outer radius minus the gap between them.
- Keep one spacing scale. Space separates levels: item < group < section.

## Reading patterns

- F and Z patterns describe tendencies on certain pages. They are not templates; strong hierarchy changes the path.
- Put the information that decides the action before the action.
- Do not rely on "the fold": show enough at the top to understand the subject and want to continue.

## Responsive

- Start from the content and from the smallest useful width. Add a breakpoint where the layout breaks, not for a device model.
- Recompose instead of stacking: order, density, image crops and navigation can change; content and functions must not disappear.
- Prefer fluid sizes (`clamp()`), `minmax()`, container queries and intrinsic layouts to a long list of breakpoints.
- Do not hide on hover what a touch user needs.
- Account for safe areas, the on-screen keyboard, landscape and very wide screens (cap line length).
- WCAG: no two-dimensional scrolling at 320 px wide, except for content that requires it.

## Depth

- Use a few elevation levels, each with a meaning: page, raised, overlay.
- One light source: shadows go the same way.
- In dark mode, show elevation mostly with lighter surfaces.
