# Components

Expected keyboard behavior for custom components: [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/). Prefer the native element when it exists.

## Every interactive component

Define: default, hover, focus, active, selected, disabled, loading, error, and long content. States must not shift the layout.

## Buttons and links

- A link goes somewhere; a button does something. Use the right element.
- Label: verb + object ("Download the invoice").
- One primary button per area. Secondary and tertiary buttons are visibly quieter.
- Destructive actions: explicit label, distance from the common action, undo or confirmation.
- Avoid a disabled button with no explanation. Letting people submit and pointing out errors is often clearer.
- While loading, keep the button's width and prevent double submission.
- An icon alone needs an accessible name, and a visible label if its meaning is not universal.

## Forms

- One column by default; group by topic. Visible label above the field; the placeholder does not replace it.
- Field width suggests the expected length. Mark optional fields, or required ones, consistently.
- Set `type`, `inputmode` and `autocomplete`; allow pasting everywhere, including passwords.
- Validate after the field is left or on submission, not from the first character. Clear the error once fixed.
- Error: next to the field, tied to it in code, with the fix. On submission, move focus to the first error or to a summary.
- Keep what was typed after an error. Do not ask for the same information twice.

| Choice | Component |
|---|---|
| One of 2 to 5 | Radio buttons |
| One of many | Select, or searchable list |
| Several | Checkboxes |
| Immediate on/off | Switch |
| Precise value | Number field, not a slider alone |
| Known date | Typed field; calendar for exploring availability |

## Navigation

- Show the current location in more than color.
- Keep main destinations visible when there are few. A menu button hides options; use it when space requires.
- Tabs: same-level views of the same subject. Breadcrumbs: deep hierarchies.
- A sticky header stays low and never hides the focused element or an anchor target.
- Search: keep the query, tolerate typos, help when there is no result.

## Overlays

- Modal: for a short task or decision that blocks the rest. Otherwise use a page, a panel or inline content.
- Focus enters the modal, stays in it, returns to the trigger on closing. Escape closes it. Never stack modals.
- Tooltip: short complement, available on hover and focus, never essential content or an interactive element.
- Toast: brief, non-critical confirmation. An error requiring action stays on screen.

## Tables and lists

- Use a table to compare across columns, a list to browse.
- Text left, numbers right, header aligned with its column. Units in the header.
- Light separators; row hover only helps if it assists reading or the row is clickable.
- On mobile: horizontal scrolling with the key column fixed, or a recomposed list. Never tiny text.
- Provide sorting, filtering and pagination according to volume, and show active filters.
- Pagination suits searching and returning; infinite scroll suits exploring, with position and footer preserved.

## Cards

- A card represents one autonomous object. If items share the same attributes to compare, prefer a list or table.
- One main click target; avoid nested links that conflict.
- Test with a missing image, a very long title and a single item.

## Media

- Reserve image dimensions to avoid layout shift.
- Carousel: only if browsing the series is the point. Visible controls, no forced autoplay, no key content on slide 3.
- Video: captions, controls, no sound by default.

## Feedback

| Situation | Expected |
|---|---|
| Empty, first use | What will appear and how to begin |
| No result | Repeat the search, offer to widen it |
| Error | Cause if known, solution, content kept |
| Success | What was done and what comes next |
| Offline | What still works, automatic retry |
