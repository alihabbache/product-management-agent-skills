# Product Management Agent Skills 🚀
### Production-Grade AI Agent Skills for Technical Product Managers (TPMs), Group PMs & Product Leaders

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skills Count](https://img.shields.io/badge/Skills-15%20Production--Ready-emerald.svg)](#skills-catalogue)
[![Category](https://img.shields.io/badge/Domain-Technical%20Product%20Management-purple.svg)](#lifecycle-mapping)
[![Compatibility](https://img.shields.io/badge/Compatible%20With-Claude%20Code%20%7C%20Cursor%20%7C%20Windsurf%20%7C%20Agentic%20LLMs-orange.svg)](#how-to-use)

A curated, battle-tested collection of **15 modular AI Agent Skills** (`SKILL.md`) engineered to automate high-friction product management toil, enforce rigorous product discovery & delivery standards, and accelerate cross-functional execution from idea to launch.

Designed and authored by **[ALi Habbache](https://github.com/alihabbache)** — Technical Product Manager.

---

## 🎯 The Problem These Skills Solve

Modern Technical Product Managers (TPMs) operate at the intersection of business strategy, deep system architecture, data analytics, and stakeholder alignment. However, up to **60% of a PM's weekly capacity** is consumed by repetitive operational overhead:

- **Vague & Bloated Artifacts**: PRDs and user stories that either miss critical architectural edge cases or are too verbose for engineering teams to consume.
- **Untrusted Analytics & Spreadsheet Hallucinations**: Standard LLMs frequently hallucinate metrics, miscalculate totals, or invent growth numbers when analyzing raw CSV/Excel dumps.
- **Inconsistent Framework Application**: RICE scoring, OKRs, and RAID logs created haphazardly across teams with undocumented assumptions.
- **Context Loss Across Lifecycle Stages**: Fragmented handoffs between user research, business case modeling, backlog refinement, telemetry instrumentation, and GTM enablement.

### The Solution: Agentic Skills Architecture
Each skill in this repository is an **executable operational protocol** (`SKILL.md`). Unlike generic prompt templates, these skills enforce:
1. **Strict Input/Output Contracts**: Pre-flight validation of required inputs and assumptions.
2. **Defensive AI Engineering**: Zero-hallucination data auditing using deterministic Python execution for numeric claims.
3. **Industry Best Practices**: Embedded frameworks including *INVEST*, *Pyramid Principle*, *RICE*, *WSJF*, *Jobs-to-be-Done (JTBD)*, and *Gherkin Acceptance Criteria*.
4. **Audience-Adaptive Output**: Artifacts tailored specifically for executive leadership, engineering squads, sales teams, or customer audiences.

---

## 🧭 Product Lifecycle Mapping

The skills cover the complete end-to-end Technical Product Management lifecycle:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               PRODUCT MANAGEMENT LIFECYCLE                             │
└────────────────────────────────────────────────────────────────────────────────────────┘
       │
       ├── 1. Discovery & Research
       │   └── customer-interview-synthesis ──── Synthesize transcripts into JTBD & themes
       │
       ├── 2. Strategy & Business Modeling
       │   ├── business-case-builder ──────────── ROI, payback, cost-benefit models
       │   └── okr-drafter ────────────────────── Outcome-driven, measurable OKRs
       │
       ├── 3. Prioritization & Roadmapping
       │   ├── prioritization-scorer ──────────── Multi-factor RICE / WSJF ranking
       │   └── roadmap-narrative ──────────────── Audience-tailored Now/Next/Later stories
       │
       ├── 4. Technical Definition & Delivery
       │   ├── prd-writer ─────────────────────── Lean, architecture-aware PRDs
       │   ├── user-story-splitter ────────────── INVEST stories with Given/When/Then criteria
       │   └── raid-log ───────────────────────── Risk, Assumption, Issue & Dependency tracker
       │
       ├── 5. Telemetry, Analytics & Auditing
       │   ├── analytics-instrumentation-plan ── Event taxonomies, properties & funnels
       │   ├── experiment-design ──────────────── A/B testing & hypothesis guardrails
       │   └── excel-analysis-audit ───────────── Zero-hallucination audited data reports
       │
       ├── 6. Go-To-Market & Enablement
       │   ├── launch-plan ────────────────────── Multi-tier cross-functional launch checklist
       │   └── sales-enablement-session ───────── Battlecards, objection handling & pitch scripts
       │
       └── 7. Stakeholder & Executive Comms
           ├── exec-one-pager ─────────────────── Pyramid Principle answer-first executive briefs
           └── stakeholder-status-update ──────── RAG status reports with blocker escalations
```

---

## 📦 Skills Catalogue

| # | Skill Name | Lifecycle Phase | Core Deliverable / Output |
|---|:---|:---|:---|
| 01 | [`customer-interview-synthesis`](./customer-interview-synthesis/) | Discovery | Structured qualitative synthesis: Top themes, JTBD, user pains, evidence frequency, and verified quotes. |
| 02 | [`business-case-builder`](./business-case-builder/) | Strategy | Financial & strategic proposal: TAM/SAM, cost drivers, revenue uplift, ROI modeling, and payback horizons. |
| 03 | [`okr-drafter`](./okr-drafter/) | Strategy | Cascaded Objectives and Key Results with baseline/target metrics, leading/lagging indicators, and confidence scores. |
| 04 | [`prioritization-scorer`](./prioritization-scorer/) | Prioritization | Weighted prioritization matrix (RICE/WSJF) with explicit variable justification and sensitivity analysis. |
| 05 | [`roadmap-narrative`](./roadmap-narrative/) | Roadmapping | Outcome-centric Now/Next/Later narrative customized for Execs, Engineering, Sales, or Customers. |
| 06 | [`prd-writer`](./prd-writer/) | Definition | Lean, high-impact Product Requirements Document: Problem, Users, Scope Boundaries, Functional Specs, and Telemetry. |
| 07 | [`user-story-splitter`](./user-story-splitter/) | Delivery | Right-sized, INVEST-compliant user stories with Given/When/Then acceptance criteria and edge cases. |
| 08 | [`raid-log`](./raid-log/) | Governance | Comprehensive RAID Matrix: Risk scoring (Probability × Impact), Assumption validation plans, Issue triage, and Dependency owners. |
| 09 | [`analytics-instrumentation-plan`](./analytics-instrumentation-plan/) | Analytics | Complete product analytics schema: Event names, trigger points, entity properties, user traits, and funnel diagrams. |
| 10 | [`experiment-design`](./experiment-design/) | Experimentation | Rigorous A/B test brief: Null/Alternative hypotheses, MDE, sample size calculation, guardrail metrics, and rollout rules. |
| 11 | [`excel-analysis-audit`](./excel-analysis-audit/) | Data Audit | Code-verified spreadsheet analysis accompanied by a deterministic `claims.json` audit trail. |
| 12 | [`launch-plan`](./launch-plan/) | Go-to-Market | Tier-based launch checklist across Product, Eng, Docs, Marketing, Legal, Support, and Customer Success. |
| 13 | [`sales-enablement-session`](./sales-enablement-session/) | Enablement | Interactive sales enablement module: Value prop, competitive differentiators, buyer personas, and objection-handling scripts. |
| 14 | [`exec-one-pager`](./exec-one-pager/) | Executive Comms | Single-page executive memo built on the Minto Pyramid Principle: Recommendation → Rationale → Evidence → Ask. |
| 15 | [`stakeholder-status-update`](./stakeholder-status-update/) | Governance | High-signal weekly/monthly status update with RAG status, milestone delta, risks, and required executive decisions. |

---

## 🛠️ How to Use These Skills

These skills follow the open agent skill specification and work seamlessly with AI coding assistants and agent environments such as **Claude Code**, **Cursor**, **Windsurf**, **OpenCode**, and custom LLM agent runtimes.

### Option 1: Global Agent Installation
Clone this repository directly into your agent's skills directory:

```bash
# Clone to your local machine
git clone https://github.com/alihabbache/product-management-agent-skills.git

# Copy skills to your global agent skills folder (example for Claude / Cursor / Bob / agent runtimes)
cp -r product-management-agent-skills/* ~/.agent/skills/
```

### Option 2: Project-Specific / Workspace Installation
Drop specific skill folders into your project workspace repository (e.g., under `.skills/` or `.agent/skills/`):

```bash
my-product-repo/
├── .agent/
│   └── skills/
│       ├── prd-writer/
│       │   └── SKILL.md
│       ├── analytics-instrumentation-plan/
│       │   └── SKILL.md
│       └── user-story-splitter/
│           └── SKILL.md
├── src/
└── docs/
```

### Option 3: Direct Prompting / Context Injection
You can also pass any `SKILL.md` directly into your LLM chat session as system context:

```text
Please act according to the instructions in prd-writer/SKILL.md.
Here are the raw notes from our customer advisory board:
[paste notes here]
```

---

## 🧬 Anatomy of a Skill (`SKILL.md`)

Every skill in this repository is built on a standardized schema:

```yaml
---
name: skill-name
description: "Precise trigger conditions and capabilities of the skill"
metadata:
  category: product-management
  version: 0.1.0
  author: ALi Habbache
---
```

1. **Pain Point**: Why this task traditionally fails or introduces risk.
2. **When to Use**: Specific trigger phrases and workflows.
3. **Required Inputs**: Explicit list of data prerequisites.
4. **Non-Negotiable Rules**: Hard constraints that prevent LLM degradation or hallucination.
5. **Execution Workflow**: Step-by-step reasoning protocol.
6. **Output Template**: Standardized markdown schema for output consistency.

---

## 🔍 Highlight: Programmatic Data Auditing (`excel-analysis-audit`)

A flagship skill in this repository is [`excel-analysis-audit`](./excel-analysis-audit/), which addresses the critical vulnerability of LLM numerical hallucinations in financial and adoption reporting.

```
┌─────────────────┐      ┌─────────────────────────┐      ┌─────────────────────────┐
│ Raw Excel / CSV │ ───► │ profile_workbook.py     │ ───► │ audit_claims.py         │
│ Data File       │      │ - Column schema & types │      │ - Independent execution │
└─────────────────┘      │ - Null rates & stats    │      │ - Exact cell coordinate │
                         └─────────────────────────┘      │ - Strict audit pass/fail│
                                                          └─────────────────────────┘
                                                                       │
                                                          ┌────────────▼────────────┐
                                                          │ Verified claims.json +  │
                                                          │ 100% Proven Exec Report │
                                                          └─────────────────────────┘
```

- Generates an exact cell coordinate and formula trace for every single number.
- Employs companion Python scripts (`profile_workbook.py`, `audit_claims.py`).
- Guarantees 0% made-up numbers in executive presentations and business cases.

---

## 👤 About the Author

**ALi Habbache** is a Technical Product Manager specializing in developer platforms, AI-assisted engineering tools, enterprise software delivery, and cloud systems.

- 💼 **LinkedIn**: [linkedin.com/in/alihabbache](https://www.linkedin.com/in/alihabbache)
- 🐙 **GitHub**: [github.com/alihabbache](https://github.com/alihabbache)
- 📂 **Portfolio**: [github.com/alihabbache/product-management-agent-skills](https://github.com/alihabbache/product-management-agent-skills)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) — free for individual, open-source, and commercial use.
