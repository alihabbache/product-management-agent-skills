---
name: prd-writer
description: "Write a lean Product Requirements Document from an idea, notes or a problem statement: problem, users, goals and non-goals, requirements, success metrics, risks and open questions. Use when asked for a PRD, a spec, a one-pager or feature requirements."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Prd Writer

## Pain point
Requirements are either missing (so engineering guesses) or bloated (so nobody reads them). The 'why' and success metrics are usually absent.

## When to use
- 'Write a PRD for...'
- Turning an idea into a spec

## Inputs
- Problem/idea notes
- Target users
- Constraints

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Write the problem statement first, with evidence. If there's no evidence, mark it as a hypothesis.
2. Define the target users and the jobs-to-be-done.
3. Set goals AND non-goals; the non-goals prevent scope creep.
4. Write requirements as user stories with priority (Must, Should, Could).
5. Define success metrics, each with a baseline and target (or `[TBD]`).
6. List the risks, dependencies and open questions, each with an owner.

## Output format
# PRD: <name>
## Problem
## Users & JTBD
## Goals / Non-goals
## Requirements
## Success metrics
## Risks & dependencies
## Open questions

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Keep it to two pages. Move detail to appendices.

## Build on it
- Pair this with `user-story-splitter` and `test-plan-from-requirements`.
