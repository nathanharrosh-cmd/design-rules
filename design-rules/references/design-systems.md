# Design systems

A system exists to make good decisions repeatable. Start with what the product already uses, not an ideal catalog.

## Tokens

| Level | Example | Role |
|---|---|---|
| Primitive | `blue-700` | Raw value |
| Semantic | `color-action` | Meaning; used in screens |
| Component | `button-background` | Local exception, only if needed |

Cover: color, typography, spacing, radius, border, shadow, duration, easing, layers, breakpoints. Themes change semantic values, not components.

## Components

- Create a shared component when the same need is stable and recurring; two similar shapes can have different roles.
- Document: purpose, when not to use it, anatomy, variants, states, content, keyboard, responsive, code example.
- Prefer composition to a component with twenty options.
- Name by function, not by appearance: `danger`, not `red`.

## Consistency

- Same function, same appearance, same word, same place.
- Allow exceptions, with a written reason and an owner.
- Audit regularly: count the grays, sizes, radii and buttons really used, then merge.

## Governance

- One source of truth between design and code.
- Version, changelog and migration path for breaking changes.
- Test components for accessibility, visual regressions and extreme content.
- Measure adoption and problems solved, not the number of components.

## Platforms

- Respect native habits: navigation, gestures, back, sharing, permissions, text sizes.
- iOS: [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/), 44 × 44 pt targets, Dynamic Type.
- Android: [Material Design](https://m3.material.io), 48 × 48 dp targets, system back.
- Share the brand across platforms, not necessarily identical components.
