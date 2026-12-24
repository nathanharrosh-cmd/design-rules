# Motion design

An animation should explain a change, confirm an action, guide attention or carry the brand. Otherwise, remove it.

## Guidelines

| Use | Duration |
|---|---|
| Hover or press feedback | 100 to 150 ms |
| Menu, tooltip | 150 to 250 ms |
| Dialog, panel | 200 to 350 ms |
| Narrative sequence | Longer, without blocking the user |

- Entering: `ease-out`. Moving on screen: `ease-in-out`. Leaving: shorter than entering.
- The more frequent an action, the subtler its animation should be, down to none at all.
- Stagger between elements: 30 to 80 ms, on few elements.
- Springs: useful for interruptible gestures; little bounce in a professional tool.
- Prefer animating `transform` and `opacity`.
- The final state must stay correct if the animation is interrupted or never runs.

## Vocabulary

Timing, easing, anticipation, follow-through, stagger, springs, micro-interactions, page transitions, shared elements, scroll-driven animation, SVG, masks, animated typography, interactive feedback.

## Tool

| Need | Choice |
|---|---|
| Simple states | CSS |
| React interface, gestures, exits | Motion |
| Timelines, complex scrolling | GSAP |
| Interactive illustration with states | Rive |
| Exported vector animation | Lottie |
| 3D that serves the message | Three.js, WebGL |
| Apple app | SwiftUI |

Start with the lightest solution.

## Reduced motion

Keep the information, remove the movement:

```css
@media (prefers-reduced-motion: reduce) {
  .panel { transition: opacity 150ms ease-out; transform: none; }
}
```

Also turn off parallax and autoplay. Do not hijack scrolling. An automatic animation lasting more than 5 seconds and shown alongside other content must be pausable (WCAG 2.2.2).
