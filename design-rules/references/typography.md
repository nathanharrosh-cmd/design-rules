# Typography

## Choosing

- Start from tone, content, languages and reading conditions. Test the font with the real text, accents and figures included.
- One family with several weights or widths is often enough. If you use two, make the difference obvious and give each a role.
- Check: distinct `I l 1` and `O 0`, needed weights, italics, tabular figures, language coverage, license, file size.

| Category | Frequent tone | Watch for |
|---|---|---|
| Humanist serif | Literary, warm | Thin strokes at small sizes |
| Didone | Fashion, prestige | Illegible when small |
| Slab serif | Solid, direct | Heaviness |
| Grotesque sans | Neutral, functional | Anonymity |
| Geometric sans | Constructed, modern | Similar letterforms in long text |
| Humanist sans | Friendly, readable | Lack of character in display |
| Monospace | Technical, tabular | Long text |
| Script, display | Event, personality | Anything beyond a few words |

These tones are cultural habits, not laws.

## Scale

- Define roles: display, title, subtitle, body, small, label. Usually 5 to 7 sizes are enough.
- Ratio: about 1.125 to 1.2 for dense interfaces, 1.25 to 1.5 for editorial pages.
- Use weight, width and space before adding another size.
- Follow heading order in the code; appearance is a separate choice.

## Setting text

- Body: 16 px minimum on the web as a guideline; 45 to 75 characters per line; line height 1.4 to 1.6.
- The longer the line, the more line height it needs. The larger the text, the less.
- Set line height without a unit and font sizes in `rem`, so that text follows user settings.
- Left-align long text in left-to-right languages. Center only short pieces.
- Avoid justified text on the web without good hyphenation.
- Uppercase: short labels only, slightly letterspaced. Never letterspace lowercase body text.
- Never fake bold, italics or small caps: load the real style.

## Micro-typography

- Use real quotation marks, apostrophes, dashes and ellipses for the language.
- Non-breaking space between a number and its unit, and before double punctuation in French.
- `text-wrap: balance` for headings, `text-wrap: pretty` for paragraphs, as progressive enhancements.
- Avoid a single word on the last line of a heading and breaks inside names, dates or prices.
- Tabular figures to compare; proportional figures in running text. Align decimals.
- Underline links in running text; color alone is not enough.

## Loading

- Load only the weights used, in WOFF2, subset if the license allows it.
- `font-display: swap` or `optional`, with a fallback of similar proportions to limit layout shift.

## Accessibility

- WCAG 1.4.4: text can be enlarged to 200% without losing content or function.
- WCAG 1.4.12: nothing is lost with line height 1.5, paragraph spacing 2, letter spacing 0.12 and word spacing 0.16 times the font size.
- Avoid text inside images; set the page `lang`.
