---
name: experiment-design
description: "Design a product experiment or A/B test: hypothesis, metric, guardrails, sample size estimate, duration and decision rule. Use when planning a test, validating a feature idea, or asked 'how do we know this works?'."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Experiment Design

## Pain point
Teams ship changes and claim success from noisy before/after comparisons, or they run underpowered tests that can't detect anything.

## When to use
- 'Let's A/B test this'
- Validating an idea

## Inputs
- Change idea
- Baseline metric and traffic

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Write the hypothesis: 'We believe <change> for <users> will <effect> measured by <metric>'.
2. Choose a primary metric and 2-3 guardrail metrics.
3. Estimate the sample size in code from the baseline, the minimum detectable effect, alpha 0.05 and power 0.8.
4. Derive the duration from traffic. If it's too long, propose alternatives (a bigger effect size, a painted door, qualitative testing).
5. Pre-register the decision rule: ship, iterate or kill.

## Output format
**Hypothesis:** ...
**Primary / guardrails:** ...
**Sample size:** n per arm (assumptions)
**Duration:** ...
**Decision rule:** ...

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Show the sample size calculation; don't guess it.

## Build on it
- Add a results-readout template.
