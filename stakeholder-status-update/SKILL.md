---
name: stakeholder-status-update
description: "Write a concise status update for stakeholders or leadership: headline, RAG status, progress, risks, decisions needed, next steps. Use for weekly or project updates, or when asked 'send an update to my manager or leadership'."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Stakeholder Status Update

## Pain point
Status updates are either too long or hide the one thing leadership must act on. Decisions needed get buried in paragraph four.

## When to use
- Weekly update
- 'Update my manager on X'

## Inputs
- Notes on progress, blockers, upcoming work

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Lead with a one-line headline and RAG status, giving the reason for anything other than green.
2. List the decisions or help needed next. This is the most important part.
3. Give 3-5 progress bullets as outcomes, not activities.
4. List the risks, each with a mitigation and owner.
5. List next steps with dates.
6. Keep it under 200 words.

## Output format
**<Project> - <RAG>:** <headline>
**Need from you:** ...
**Progress:** ...
**Risks:** ...
**Next:** ...

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Don't soften red statuses.

## Build on it
- Add your sign-off and tone preferences in CONTEXT.md.
