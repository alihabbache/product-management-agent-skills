---
name: launch-plan
description: "Build a product or feature launch plan and checklist across product, engineering, docs, enablement, marketing, support and legal, with tiering, owners and dates. Use when preparing a release launch, GA, or major announcement."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Launch Plan

## Pain point
Launches fall short because enablement, docs or support readiness lag behind engineering. Sellers hear about features from customers.

## When to use
- 'Plan the launch for X'
- GA readiness

## Inputs
- What's launching, the date, audiences
- Launch tier (major/minor)

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Set the launch tier (1-3) and scale the activities to match.
2. Define the positioning: who it's for, the problem, the key message, and proof.
3. Build a checklist by function: docs, release notes, enablement, demo, web/blog, social, support training, legal review, analytics.
4. Assign an owner role and a date relative to launch (T-14, T-7, T0, T+7).
5. Define launch success metrics and a T+30 review.

## Output format
**Tier:** ...
**Positioning:** ...
| Function | Task | Owner | Due (T±) | Status |
|---|---|---|---|---|
**Success metrics:** ...

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Keep unannounced launch details out of shared repos.

## Build on it
- Pair this with `release-notes-generator` and `sales-enablement-session`.
