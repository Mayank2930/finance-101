# Finance 101: product documentation

Finance 101 (working name) is an India-first, goal-based savings coach. Employers sponsor it for early-career staff. Each person saves for the goals they choose, such as an emergency buffer, a phone, fees, travel or a wedding. All of it is kept in one savings account they already own, with the goals tracked as jars in the app. When their total savings grow, their employer adds a capped match. The app creates an emergency jar by default and suggests building a 1-month buffer first. Once that buffer exists, it helps people learn to grow their money. It does this with lessons, calculators and a "ready to grow" checklist, and users then invest on a regulated platform of their own choice. It never recommends products and earns no commissions. Finance 101 never holds anyone's money, and the coach follows fixed scripts with no free-form AI.

This folder describes the product as it would be built under the **approved plan v3** ([../planning/plan-v3.md](../planning/plan-v3.md), approved 2026-12-21). Where these docs and the plan disagree, the plan wins. Anything marked **Proposed (not yet decided)** is a design suggestion that no gate has approved yet. Anything marked **[assumption — verify]** is an outside fact, usually legal, regulatory or platform-related, that a named Phase 0 gate must confirm.

**Status:** pre-build. Phase 0 runs before any production code is written. Phase 0 covers adviser opinions, the evidence (forgery) test, payroll workshops and employer sales. See [08-delivery-roadmap.md](08-delivery-roadmap.md).

## Contents

| # | Document | What it covers | Read it if you are… |
|---|---|---|---|
| 01 | [Product overview](01-product-overview.md) | Vision, users, USP, business model and the revenue covenant, reward system, metrics | anyone new to the project |
| 02 | [Features](02-features.md) | MVP feature catalogue with acceptance criteria, the coaching boundary, out of scope, later roadmap | product, design, QA |
| 03 | [User journeys](03-user-journeys.md) | Step-by-step flows for employees, HR, payroll, ops and support, plus the screen inventory | design, engineering, support |
| 04 | [Architecture](04-architecture.md) | System context, containers, components, data model, API outline, deployment, NFRs, ADRs | engineering |
| 05 | [Security and privacy](05-security-privacy.md) | Data flows, retention, threat model, recovery, audit log, incident plan, compliance mapping | engineering, counsel, employer security reviewers |
| 06 | [Money flow and ledger](06-money-flow-and-ledger.md) | Payout routes, cycle timing, the high-water-mark reward rule, award states, reconciliation | engineering, payroll partners, finance |
| 07 | [Pilot and analytics](07-pilot-and-analytics.md) | The pre-registered randomised pilot, KPIs, analytics events, employer reporting | research, product, employer buyers |
| 08 | [Delivery roadmap](08-delivery-roadmap.md) | Phases and gates, timelines, economics, risks, decision log, runbooks | founders, investors |

## Key terms

| Term | Meaning |
|---|---|
| **P-Bank** | The employer pays the match by bank transfer into the employee's nominated account, with a fixed narration. This is the default route, and the only one whose pilots count as evidence that the match works |
| **P-Slip** | The match is paid as a line on the payslip. Used for operational pilots only |
| **P-Provider** | An authorised payout provider pays the match. Not in the MVP |
| **Nominated account** | A savings account in the employee's own name that is not their salary account. All of the user's goal jars live here |
| **Goal jar** | A goal the user names, with a target and an optional date. The user divides the account balance between jars themselves, and we don't verify that split. An Emergency jar is created by default |
| **Cycle and T_k** | One payday-to-payday period. T_k is cycle k's balance cutoff, 7 days after payday |
| **AB (adjusted balance)** | The nominated account's balance minus the employer credits identified since the baseline |
| **H (high-water mark)** | The highest adjusted balance observed at an accepted cutoff, including growth above the cap. The match applies only to growth above H, so the same money can't earn twice within a programme year. H resets at each annual renewal |
| **Arms A, B and C** | Pilot groups. A gets reminders plus a fixed ₹1,000 participation payment. Paying arm A only is the default until the statistician and ethics review (G-S) decide whether every arm gets it. B gets a 50% match capped at ₹500 a cycle. C gets B plus a ₹500 starter |
| **Ready to grow** | A checklist that unlocks once the user's 1-month buffer exists. It hands off to a regulated platform the user chooses. We never name a platform, link to one or take a fee from one. During the pilot it stays off until after T_3 |
| **G0** | The go/no-go gate at the end of Phase 0: three signed and secured pilots, all opinions in, and the cash in the bank |
| **Programme owner** | The HR person who runs the programme at an employer. Sees aggregate reports only |
| **Payroll approver** | The employer's payroll or finance person who approves payment files |
| **Ops reviewer** | Our staff member who checks bank-statement evidence |

## Diagrams

All diagrams are written in [Mermaid](https://mermaid.js.org/) and render directly on GitHub. Each document keeps its diagrams next to the text they explain.

## Provenance

These documents derive from plan v3, approved 2026-12-21 and amended the same day: the Phase 3 table now covers every outcome, the Phase 1 sequence is corrected, and the payday is the employer's payroll date. Each document ends with its open decisions.
