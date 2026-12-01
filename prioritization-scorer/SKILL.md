---
name: prioritization-scorer
description: "Score and rank a list of features, ideas or initiatives using RICE, WSJF or a weighted model, making assumptions explicit and showing sensitivity. Use when asked to prioritise a backlog or roadmap candidates, or to compare options."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Prioritization Scorer

## Pain point
Prioritisation is decided by the loudest voice. Scores without visible assumptions feel arbitrary and get relitigated.

## When to use
- 'Prioritise these'
- Roadmap planning
- Quarterly planning

## Inputs
- List of items
- Chosen framework (default RICE)
- Any data on reach, impact or effort

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Confirm the framework and the scales (e.g. RICE impact 0.25-3, confidence %).
2. Score each item, writing the assumption behind every input.
3. Compute the scores in code and rank the items.
4. Run sensitivity: which rankings flip if the uncertain inputs change by ±1 step?
5. Call out strategic items that the scoring undervalues (enablers, compliance).

## Output format
| Item | Reach | Impact | Confidence | Effort | Score | Key assumption |
|---|---|---|---|---|---|---|

**Fragile rankings:** ...
**Strategic overrides to discuss:** ...

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Mark inputs without data as estimates.

## Build on it
- Add a strategic-fit multiplier tied to your OKRs.
