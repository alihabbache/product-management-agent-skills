---
name: user-story-splitter
description: "Split epics or large stories into small, INVEST-compliant user stories with Given/When/Then acceptance criteria, using proven splitting patterns. Use when a story is too big, during refinement, or when asked to break down an epic."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# User Story Splitter

## Pain point
Oversized stories carry over sprint after sprint, hide risk, and can't be tested incrementally.

## When to use
- Backlog refinement
- 'Break this epic down'

## Inputs
- Epic or story
- Optional: technical constraints

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Apply the splitting patterns: workflow steps, business rule variations, data variations, interfaces, CRUD operations, happy path then edge cases, spike then implementation.
2. Write each story as 'As a <persona>, I want <capability> so that <benefit>'.
3. Give each story 2-5 acceptance criteria in Given/When/Then.
4. Check each story against INVEST and flag any that fail.
5. Suggest a delivery order, with the thinnest valuable slice first.

## Output format
| # | Story | Pattern used | INVEST issues |
|---|---|---|---|

### Story 1 acceptance criteria
```gherkin
Given ...
When ...
Then ...
```

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Don't split by technical layer (UI, API, DB) unless there's no alternative.

## Build on it
- Add your team's definition of ready.
