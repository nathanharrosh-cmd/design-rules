# Fundamentals

The short version, enough for most pages. Each topic has its own detailed file, listed in SKILL.md.

Values marked "guideline" are starting points to adjust by eye. Those marked WCAG are level AA requirements.

| Principle | What it brings | Question to ask |
|---|---|---|
| Visual hierarchy | Guides the eye | If you blur the screen, does the essential still stand out? |
| Composition | Organizes space | Is there an entry point and a path? |
| Typography | Character and reading | Does the text alone already carry the identity? |
| Contrast | Separates what matters | Are the differences bold or timid? |
| Alignment | Precision | Does every edge have a reason? |
| Spacing | Breathing room and grouping | Are things that belong together closer? |
| Proportion | Balance | Does one element clearly dominate? |
| Color | Identity and emotion | Does each color have a role? |
| Consistency | Recognizable language | Same function, same appearance? |
| Ergonomics | Intuitive use | Can people act without an explanation? |
| Accessibility | Use by everyone | Is it usable by keyboard and without color? |
| Motion | Gives meaning | What is lost if you remove it? |

## Typography

- Stick to one or two families with clear roles. Choose for the brand's tone, not out of habit.
- Guidelines: 16 to 18 px body text; 45 to 75 characters per line; line height of 1.4 to 1.6 for text and 0.95 to 1.2 for large headings.
- Tighten large headings slightly; open up small caps slightly.
- Use tabular figures in tables and for changing prices.
- Follow the typographic rules of the content's language. In French, for example: curly apostrophes, « » quotation marks, a non-breaking space before `: ; ! ?`, accented capitals. Check that the font covers the characters you need.
- Check font licenses and provide a fallback font.

## Color

- Assign roles: background, surface, text, secondary text, border, accent, success, error.
- Save the accent for what deserves attention; if it is everywhere, it signals nothing.
- Never convey a state through color alone.
- Dark mode is composed separately: it is not an inversion.
- WCAG: 4.5:1 for text; 3:1 for large text (24 px, or about 18.7 px bold) and for meaningful component outlines.

## Grid and spacing

- Choose a spacing scale and stick to it. Guideline: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- Space inside a group stays smaller than space between groups.
- A grid is there to enable deliberate breaks, not just equal columns.
- Vary the rhythm of sections: dense, calm, full-width, narrow.

## Perception (Gestalt)

Proximity, similarity, continuity, closure, figure-ground and common region. Before adding a card or border, try grouping through proximity and alignment.

## Interface

- One main action per screen, named for its outcome: "Book a table" rather than "Submit".
- Put help and errors next to the field concerned, say how to fix them, keep what was typed.
- Touch targets: 24 × 24 px minimum (WCAG 2.2, with exceptions); comfort guideline: 44 × 44.
- Buttons and fields do not inherit the page's font: set family, size and weight explicitly, then compare them on screen.
- `display: grid` or `flex` on an element overrides its `hidden` attribute. Add `[hidden] { display: none !important; }`.
- An empty state says what is happening and removes the controls that can no longer work.
- Prefer native HTML elements; a custom component must reproduce their keyboard behavior.
- WCAG: content usable at 320 px wide without horizontal scrolling, except for cases such as tables and maps.

## Images and icons

- Choose one treatment (framing, light, grain, color) and apply it everywhere.
- Keep a single icon family with a constant stroke width.
- Write useful alt text; leave it empty for a decorative image.
- Check usage rights.
