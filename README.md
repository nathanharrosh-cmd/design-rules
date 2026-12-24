# Design Rules

A skill for Claude Code and Codex that helps design and critique web and mobile interfaces, without the generic look of AI-generated sites.

## What it does

- **Create**: framing, art direction, build, checks.
- **Audit**: issues ranked by impact, each with an exact fix.
- **Score**: a grid out of 100, with no made-up score for what was not tested.
- **Look up**: detailed rules on layout, typography, color, UX, components, accessibility, brand, writing, design systems and data.
- **Measure**: WCAG contrast with a small dependency-free Python script.

## Install

```bash
git clone https://github.com/nathanharrosh-cmd/design-rules.git
cd design-rules
```

For Claude Code:

```bash
mkdir -p ~/.claude/skills && cp -R design-rules ~/.claude/skills/
```

For Codex:

```bash
mkdir -p ~/.agents/skills && cp -R design-rules ~/.agents/skills/
```

Then open a new session.

## Use

The skill triggers on design requests. To call it directly: `/design-rules` in Claude Code, `$design-rules` in Codex.

- "Create a home page for a ceramics studio in Lyon."
- "Audit this page and give me the three highest-value fixes."
- "My site looks too AI-made, suggest a real direction."

## Contents

```text
design-rules/
├── SKILL.md                      Main method
├── agents/openai.yaml            Display in Codex
├── references/                   Read only when needed
│   ├── accessibility.md          WCAG 2.2, keyboard, tests
│   ├── anti-patterns.md          Avoiding the generic look
│   ├── brand-and-imagery.md      Identity, logo, icons, photos, story
│   ├── collection-program.md     300 references and 150 templates
│   ├── color.md                  Palette, contrast, dark mode
│   ├── components.md             Buttons, forms, navigation, tables
│   ├── content.md                Interface writing
│   ├── data-visualization.md     Charts and dashboards
│   ├── design-systems.md         Tokens, components, platforms
│   ├── evaluation.md             Scoring out of 100
│   ├── fundamentals.md           The essentials on one page
│   ├── layout.md                 Hierarchy, Gestalt, grid, responsive
│   ├── motion.md                 Animation
│   ├── movements.md              Movements, styles, designers
│   ├── production-ready.md       Backend and security
│   ├── references.md             Where and how to research
│   ├── typography.md             Choosing and setting type
│   └── ux.md                     Laws of UX, structure, flows
└── scripts/contrast.py           WCAG contrast
```
