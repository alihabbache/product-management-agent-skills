---
name: customer-interview-synthesis
description: "Synthesise customer interviews, call transcripts or feedback into themes, pains, jobs-to-be-done and opportunities, with evidence counts and de-identified quotes. Use after research calls or when given transcripts or notes."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Customer Interview Synthesis

## Pain point
Research insights stay in individual notes. Synthesis is skipped or biased toward the last call, so the roadmap isn't evidence-backed.

## When to use
- Transcripts/notes pasted
- 'What did we learn from these calls?'

## Inputs
- Interview notes or transcripts

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. De-identify: replace names and companies with segment labels.
2. Code each note into observations: pain, goal, workaround, quote.
3. Cluster the observations into themes and count how many participants mention each.
4. Write each theme as an insight: '<who> struggles with <what> because <why>, leading to <impact>'.
5. Separate strong signals (several participants) from single anecdotes.
6. Turn each insight into an opportunity ('How might we...').

## Output format
| Theme | # participants | Insight | Evidence (quote) | Opportunity |
|---|---|---|---|---|
## Surprises / contradictions

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Quotes must be verbatim from the input. Never fabricate them.

## Build on it
- Maintain a running insight repository.
