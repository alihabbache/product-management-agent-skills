---
name: business-case-builder
description: "Build a business case for an investment or new offering (e.g. a SaaS delivery model, a new feature, a tool): problem, options, costs, benefits, ROI and payback model, risks and recommendation, with all assumptions explicit. Use when justifying investment or proposing a new offering to leadership."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Business Case Builder

## Pain point
Proposals are rejected not because they're wrong but because the numbers are unsupported, the options weren't compared, or the risks were hidden.

## When to use
- 'Build a business case for X'
- Investment proposal

## Inputs
- Proposal
- Any cost/revenue data
- Strategic context

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Define the problem or opportunity and the cost of doing nothing.
2. Compare at least 3 options, including 'do nothing'.
3. Build a simple model in a spreadsheet or code: costs, benefits, ROI, payback, with an assumptions table.
4. Run scenarios: conservative, base and optimistic.
5. Assess the risks and the strategic fit.
6. Recommend an option, with decision criteria and next steps.

## Output format
## Executive summary
## Options compared
## Financial model (assumptions table + scenarios)
## Risks
## Recommendation & next steps

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- No figure without a source or a labelled assumption.
- Keep confidential financials out of shared repos.

## Build on it
- Add a reusable model template (xlsx).
