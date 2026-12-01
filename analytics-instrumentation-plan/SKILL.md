---
name: analytics-instrumentation-plan
description: "Design an analytics instrumentation plan (event taxonomy, properties, naming conventions, funnels) for product analytics tools such as Amplitude, Mixpanel or Segment, tied to the questions and metrics it must answer. Use when planning tracking, fixing measurement gaps, or defining events."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Analytics Instrumentation Plan

## Pain point
Products are instrumented ad hoc: inconsistent event names, missing properties, and the questions leadership asks can't be answered.

## When to use
- 'What should we track?'
- Measurement gap blocking a metric
- New feature launch

## Inputs
- Metrics/questions to answer
- Current events (if any)
- Key user journeys

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Start from the questions: list the 5-10 decisions the data must support.
2. Map the user journeys and the value moments.
3. Define the events in Object-Action form (e.g. `Pipeline Run Completed`), each with its required properties and types.
4. Define the user and account properties, and the identity strategy (anonymous to known, account-level grouping).
5. Define the funnels and the cohort definitions that the metrics need.
6. Mark which existing events to keep, rename or deprecate, and add a QA checklist.

## Output format
| Event | Trigger | Properties (type) | Answers question # | Status (new/keep/rename) |
|---|---|---|---|---|
## Funnels
## QA checklist

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- No personal data in event properties unless approved under privacy policy.

## Build on it
- Add a tracking plan CSV export for engineering.
