---
name: raid-log
description: "Create or update a RAID log (Risks, Assumptions, Issues, Dependencies) from project notes, with likelihood, impact, owner and mitigation. Use when managing a project or release, or when asked 'what could go wrong?'."
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---

# Raid Log

## Pain point
Risks are discussed in meetings and then forgotten until they become issues. Dependencies on other teams surface too late.

## When to use
- Project kickoff
- Meeting notes
- 'Track risks for this'

## Inputs
- Project notes, plans, meeting transcripts

If a required input is missing, ask for it once. If you can't ask, state your assumption and continue.

## Workflow
1. Extract the candidate risks, assumptions, issues and dependencies from the notes.
2. Score each risk's likelihood and impact (1-5) and compute the exposure.
3. Give each item an owner role, a mitigation or next action, and a review date.
4. Flag assumptions that, if wrong, would become high risks.
5. Sort by exposure and surface the top 5.

## Output format
| Type | Item | L | I | Exposure | Owner | Mitigation/Action | Review |
|---|---|---|---|---|---|---|---|

## Guardrails
- If a `CONTEXT.md` file exists, read it first for product, audience and tone context.
- Separate facts from assumptions. Label estimates and never invent numbers.
- Use roles rather than personal names if the log will be shared broadly.

## Build on it
- Export to Planner/Jira format.
