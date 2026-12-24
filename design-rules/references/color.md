# Color

## Building a palette

1. Start from the subject: material, place, object, brand history, light.
2. Choose the dominant color and its area before the accent.
3. Build neutrals slightly tinted toward the palette, if it suits the brand.
4. Give each color a role. Name tokens by function: `surface`, `text`, `action`.
5. Test on the real layout: color changes with area and neighbors.

The 60/30/10 split is a starting point, not a rule.

## Relationships

| Scheme | Effect | Risk |
|---|---|---|
| Monochrome | Calm, unified | Flat without strong value differences |
| Analogous | Natural, soft | Weak accents |
| Complementary | Energetic | Vibration at equal saturation |
| Split complementary | Lively, easier to balance | Too many accents |
| Triadic | Playful | Needs one clear dominant |

- Value (light and dark) does most of the work. Check the page in grayscale.
- Vary saturation: one vivid color among quieter ones reads better than several vivid ones.
- Work in a perceptual space such as OKLCH to build even scales.

## Meaning

- Associations depend on culture, industry and context. "Blue means trust" is not an argument.
- Respect conventions where a mistake is costly: error, warning, success.
- Never use color alone: add text, an icon, a shape or a pattern.
- Keep the action color for actions. A decorative element in that color looks clickable.

## Contrast

- WCAG AA: 4.5:1 for text, 3:1 for large text, 3:1 for the visual information needed to identify components and states.
- Placeholder text, text on images, hover and focus states count too. Inactive components are exempt but should remain understandable.
- On a photo, measure at the lightest and darkest points behind the text; add a solid area or a scrim if needed.
- Simulate color vision deficiencies for charts, maps and statuses.

## Dark mode

- Compose it separately with the same roles.
- Avoid pure white on pure black for long reading if it glares; keep strong contrast.
- Reduce the saturation of large areas, lighten accents if needed, then measure every pair again.
- Adapt images, logos, shadows and charts. Follow `prefers-color-scheme` and let people choose if a setting exists.

## Gradients and effects

- A gradient needs a reason: light, depth, a scale of values, a transition.
- Check for banding, muddy midpoints and text contrast along the whole gradient.
