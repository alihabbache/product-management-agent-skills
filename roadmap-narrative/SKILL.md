---
name: roadmap-narrative
description: "Turn a list of roadmap items into a Now/Next/Later narrative organised by outcomes and themes, tailored to an audience (executives, sales, customers, engineering). Use when presenting or writing up a roadmap."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Roadmap Narrative

## Pain point
Roadmaps presented as feature lists with dates create false commitments and don't explain the strategy, so every audience misreads them.

## When to use
- 'Present the roadmap to <audience>'
- Roadmap deck or doc

## Inputs
- Roadmap items with status
- Strategy/themes
- Audience

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Group the items into 3-5 outcome themes (problems solved, not features).
2. Place each theme in Now (committed), Next (planned) or Later (exploring), with confidence decreasing from left to right.
3. For each theme, write the why, the customer outcome and how success will be measured.
4. Tailor the detail to the audience: executives get outcomes and investment; sales gets what they can say; engineering gets dependencies.
5. Add a disclaimer about forward-looking statements where it's external.

## Output format
## Strategy in one line
| | Now | Next | Later |
|---|---|---|---|
| Theme | ... | ... | ... |
## Theme narratives
## What we're NOT doing

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Never present Next/Later items as committed dates.
- External audiences: follow your company's forward-looking statement policy.

## Build on it
- Add a sales-safe version generator.
