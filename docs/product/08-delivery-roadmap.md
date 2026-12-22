# 08. Delivery roadmap, economics, risks and decisions

The phased path from gates to a pilot decision, with what each phase costs, what can go wrong, what has been decided, and which runbooks operations needs.

Source: plan v3 §1 (phases, gates, G0 scenarios, critical path, Phase 1 work breakdown), §2e (economics and cash), §5 (risk register), §6 (founder decisions); §2a, §2d and §2f for runbook scope.

Related: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

---

## 1. Phases at a glance

| Phase | Length | Purpose | Ends with |
|---|---|---|---|
| **0. Gates and demand test** | 22–40 weeks; no production build | Close legal, verification, route, statistics and pricing gates; sign three P-Bank pilots | **G0** |
| **1. Build** | Build planned at 14 weeks (10 build + 2 VAPT + 2 remediation and retest), after staffing, plus about 1 build week for the growth features (growing-money amendment). Store submission only after the retest passes (weeks 15–16). Store review, final ethics approval and payroll dry runs depend on vendors (about weeks 14–16) | Build the MVP, freeze, test, fix, submit | Phase 1 exit (the pre-enrolment gate), however long that takes |
| **2. Pilot run** | About 18 weeks | Enrol, run three cycles, measure, pay, report | Phase 2 exit |
| **3. Decide** | — | Apply the Phase 3 table top to bottom | Safety hold, Go, Inconclusive, Margin hold, or Stop |
| **4. All-in-one platform** (all-in-one vision amendment) | No fixed scope or budget yet | Only after a Phase 3 Go: aggregated bank balances, expense tracking, a read-only investment view, a transparent 0–100 wellness score and cross-account goal timelines, through a regulated AA partner. Details are Proposed; see [09-vision-and-platform.md](09-vision-and-platform.md) | Phase 4 gates: an AA partner contract and regulatory opinion; a DPIA for aggregated data; a security uplift (re-run the VAPT and review encryption scope); pricing for the consumer tier; G-L1 sign-off on the investment display and the wellness score |

Phases 0–3 are unchanged by the vision: savings is the wedge. **Goal timelines and the on-track view are already in the MVP** (a small addition to the goal jars): each goal may have a target date and shows "on track", "behind" or "ahead" from the user's own recent saving, in the app only and never as an alert.

**Owner types:** *process* (founders, ops, sales), *code* (our engineering), *infra* (cloud setup we configure), *vendor* (advisers, employer payroll and finance, banks, UPI apps, app stores, VAPT firm, statistician, ethics committee). For vendor steps, which we don't control, the plan sets deadlines and fallback branches. No fixed price is shown and no contract is signed before the Phase 0 gates close, and no participant is enrolled before the Phase 1 pre-enrolment gate.

---

## 2. Phase 0: gates and demand test

Throwaway test harnesses are allowed (step 0.4). No production code is written before G0.

### 2.1 Steps

| # | Step | Owner |
|---|---|---|
| 0.1 | Board policy adopting the covenant word for word; changeable only by a recorded founder resolution | process |
| 0.2 | ICP and target list: tech or services firms with monthly payroll, a fixed input cut-off, a named benefits owner, and at least 400 HR-verifiable staff with 3 years' tenure or less. About 40 targets to reach 20 qualified pitches | process |
| 0.3 | Engage advisers in week 1: regulatory, tax and employment, privacy, statistician, ethics committee | vendor |
| 0.4 | Interim tester-panel protocol, then a throwaway UPI harness including the destination-binding test | code, process |
| 0.5 | Adversarial evidence test, only under the approved tester protocol | process, vendor |
| 0.6 | Payroll and finance workshops with at least 3 prospects, no participant data | process, vendor |
| 0.7 | 20–30 discovery interviews, no statements collected | process |
| 0.8 | Non-binding commercial discovery from week 4 ("indicative, not an offer"); security-pack review from week 8 using draft pack v0.2 | process |
| 0.9 | Statistician's power simulation; ethics pre-review of protocol, consent and participation payment | vendor |
| 0.10 | App-store finance-policy feasibility check for both stores | process |
| 0.11 | Fix prices, templates and the funding mechanism; finish pack v1 and pitch kit | process |
| 0.12 | Qualified pitches and signatures | process |
| 0.13 | Raise funds for the G0 cash test; line up named engineers (offers conditional on G0) and their person-loaded Phase 1 estimate | process |

### 2.2 Gates

Weeks count from the start of Phase 0. A late gate delays pricing and signatures; its criteria never relax.

| Gate | Due | Closes when | If it fails |
|---|---|---|---|
| G-L1 Regulatory | W10 | Written opinion meets the acceptance criteria, including the participant-funding mechanism and the growth content: lessons, calculators and the ready-to-grow hand-off stay outside SEBI's investment-adviser and research-analyst rules and any rules on associating with unregistered entities **[assumption — verify]** | Redesign the affected flows; re-gate |
| G-L2 Tax and employment | W10 | Route-specific opinion, including unpayable earned amounts and leavers | No approved route means no contracts |
| G-L3 Privacy | W10 | Opinion; role table and DPA template approved. Tester protocol approved earlier, by W4 | Fix the data flows; re-gate |
| G-V Verification | W12 | One evidence method passes; high-water rule and destination binding pass their tests | No cash conditioned on evidence and no "verified" claims. Founders choose a flat employer contribution, waiting for Account Aggregator access through a regulated partner, or stopping |
| G-R Route | W12 | P-Bank approved by tax, privacy and at least 3 prospect payroll teams | No efficacy study as designed. Founders choose operational pilots on P-Slip, a redesign or stopping |
| G-S Statistics and ethics | W14 | Simulation signed off; ethics pre-review has no unresolved objection | Fix the design |
| G-P Pricing | W14 | Prices, templates and funding mechanism reflect G-L, G-R, G-V and G-S outputs | No fixed offers until fixed |

### 2.3 G0 scenarios and cost

From G-P (W14), signature takes 3–6 months plus 4–8 weeks of security review. Starting discovery and security review before G-P (step 0.8) overlaps part of that.

| Scenario | Assumption | G0 week | Phase 0 cost |
|---|---|---|---|
| Fast | Signature about 8 weeks after G-P | W22 | ₹28 lakh |
| Base | 16 weeks after G-P | W30 | ₹36 lakh |
| Delayed (hard stop) | 26 weeks after G-P | W40 | ₹45 lakh |

Phase 0 cost is about ₹4 lakh a month of team and tools, plus about ₹8 lakh of one-off spend on advisers, the tester panel and the evidence test. **Phase 0 is funded to the delayed case.** If G0 is not met by W40, the outcome is "G0 failed".

### 2.4 G0 exit criteria (all five must hold)

1. **Three efficacy pilots signed on P-Bank.** Each fee has cleared and is non-cancellable except for a launch failure on our side. A fourth same-route employer is signed, or has a dated decision, as the reserve. A P-Slip operations-only signature doesn't count.
2. **Each order form commits:** HR-verified eligible headcount and invitations at or above the 400 per-employer minimum, with a combined total at or above 1,930; randomisation; budgets for match, starter, participation payments and on-cost, secured by the approved funding mechanism; payroll dry-run terms.
3. **All Phase 0 gates are closed,** including the ethics pre-review and the app-store check.
4. **Unrestricted cash covers the post-G0 model,** including a complete post-results sales cycle. Pilot fees don't count.
5. **The named team has given a person-loaded Phase 1 estimate** of no more than 16 weeks. If longer, the founders re-plan the scope before spending.

---

## 3. Timeline

The plan fixes weeks, not calendar dates. The chart below uses a **notional start date (week 1 = 2027-01-04) for illustration only**; read it in weeks. Phase 0 is shown for the base scenario (G0 at W30). Phase 1 and 2 bars follow the plan's work breakdown; their exact placement within the phase is illustrative. Store submission starts only after remediation and retest finish, and enrolment starts only after the full pre-enrolment gate; vendor-dependent steps can push both later.

```mermaid
gantt
    title Finance 101 delivery, base scenario (notional dates, read as weeks)
    dateFormat YYYY-MM-DD
    axisFormat %d %b %y

    section Phase 0 base
    Advisers engaged and tester protocol W1-4      :p01, 2027-01-04, 28d
    Legal opinions G-L1 G-L2 G-L3 due W10          :p02, 2027-01-04, 70d
    UPI harness and payroll workshops              :p03, 2027-02-01, 56d
    G-V evidence test and G-R route gate due W12   :p04, 2027-03-01, 28d
    G-S statistics and ethics pre-review due W14   :p05, 2027-02-15, 56d
    Commercial discovery from W4                   :p06, 2027-01-25, 77d
    Security pack review from W8                   :p07, 2027-02-22, 49d
    G-P pricing due W14                            :p08, 2027-03-29, 14d
    Qualified pitches and signatures               :p09, 2027-04-12, 112d
    G0 at W30                                      :milestone, g0, 2027-08-02, 0d

    section Phase 1
    Staffing of named team                         :p11, 2027-08-02, 28d
    Build weeks 1-10                               :p12, after p11, 70d
    Code freeze and final VAPT weeks 11-12         :p13, after p12, 14d
    Remediation and retest weeks 13-14             :p14, after p13, 14d
    Payroll dry runs with fake data                :p15, 2027-11-15, 21d
    Final ethics approval and pre-registration     :p16, 2027-11-15, 28d
    Store submission after retest weeks 15-16      :p17, after p14, 14d
    Pre-enrolment gate                             :milestone, pe, after p17, 0d

    section Phase 2
    Enrolment window 14 days                       :p21, after pe, 14d
    Three cycles to T_3                            :p22, after p21, 84d
    T_3 evidence window and data lock              :p23, after p22, 14d
    Analysis and reports and participation payments :p24, after p23, 14d
    Phase 3 decision                               :milestone, p3, after p24, 0d
```

### Gate sequence

```mermaid
flowchart TD
    S0["Phase 0 starts"] --> ADV["Advisers engaged, tester protocol approved by W4"]
    ADV --> GL["G-L1, G-L2, G-L3 opinions (W10)"]
    GL --> GV{"G-V evidence method passes? (W12)"}
    GV -->|"No"| GVF["Flat contribution, wait for Account Aggregator, or stop"]
    GV -->|"Yes"| GR{"G-R P-Bank approved? (W12)"}
    GR -->|"No"| GRF["P-Slip operational pilots, redesign, or stop"]
    GR -->|"Yes"| GS["G-S statistics and ethics pre-review (W14)"]
    GS --> GP["G-P pricing (W14)"]
    GP --> SIG["Qualified pitches and signatures (W22 to W40)"]
    SIG --> G0{"G0: all five conditions met by W40?"}
    G0 -->|"No"| G0F["G0 failed"]
    G0 -->|"Yes"| P1["Phase 1 build, freeze, VAPT, retest, then store submission"]
    P1 --> PEG{"Pre-enrolment gate: acceptance tests pass, no open high or critical VAPT finding after retest, counsel-approved copy, payroll dry runs done, ethics approval and public pre-registration, store approval, runbooks rehearsed?"}
    PEG -->|"No"| FIX["Fix, second retest or re-review, enrolment waits"]
    FIX --> PEG
    PEG -->|"Yes"| P2["Phase 2 pilot, three cycles"]
    P2 --> SH{"Row 1 check: any stop event unresolved?"}
    SH -->|"Yes"| HOLD["Safety hold: no Go, no extension, resolve within 8 weeks then re-apply table, else stop"]
    HOLD -.->|"Resolved"| GOQ
    SH -->|"No"| GOQ{"Row 2 check: efficacy Go, at least 2 renewals at minimum ACV, margin at least 60%?"}
    GOQ -->|"Yes"| GO["Go: raise next round, post-results sales cycle, automate"]
    GO --> P4G{"Phase 4 gates met? AA partner contract and regulatory opinion, DPIA, security uplift, consumer-tier pricing, G-L1 sign-off on investment display and wellness score"}
    P4G -->|"Yes"| P4["Phase 4 all-in-one platform (Proposed scope)"]
    P4G -->|"No"| WEDGE["Stay on the wedge savings product"]
    GOQ -->|"No"| INCQ{"Row 3 check: efficacy Inconclusive and at least 2 renewals at minimum ACV?"}
    INCQ -->|"Yes"| INC["Inconclusive: one registered extension cohort"]
    INCQ -->|"No"| MHQ{"Row 4 check: efficacy Go and at least 2 renewals, margin below 60%?"}
    MHQ -->|"Yes"| RWQ{"At least 12 months of runway?"}
    RWQ -->|"Yes"| MH["Margin hold: up to 2 quarters cutting cost to serve and testing a higher price, then re-measure"]
    RWQ -->|"No"| PRS["Founders choose: price rise or stop"]
    MH -.->|"60% or more"| GO
    MH -.->|"Still below 60%"| PRS
    MHQ -->|"No"| STOP["Row 5: stop the match model, paid consumer tier only if retention supports it"]
    HOLD -.->|"Not resolved"| STOP
    G0F --> STOP
```

---

## 4. Critical path

Advisers and tester protocol (W1–4) → opinions (W10) → evidence test and route gate (W12) → statistics, ethics pre-review and pricing (W14) → signatures (W22–40) → G0 → named team starts (target within 4 weeks) → build → code freeze → final VAPT → remediation and retest → store submission and final ethics approval → payroll dry runs → enrolment.

---

## 5. Phase 1: build

The build is planned at 14 weeks: **10 build weeks, then 2 weeks of final VAPT, then 2 weeks of remediation and retest.** Final ethics approval and the payroll dry runs depend on vendors and run alongside the VAPT and retest (weeks 12–15); store review follows submission. **No store submission happens before the retest passes** (weeks 15–16). Enrolment waits for the full Phase 1 exit below, however long that takes. The growing-money amendment adds **about 1 build week** (mainly the calculators and the ready-to-grow flow, plus counsel review of the growth lessons), **about ₹3 lakh, covered by the 20% contingency** in the cash model. It assumes 3 engineers and a half-time designer. The 14 weeks plus the growth week are an estimate, to be replaced by the named team's person-loaded schedule (G0 condition 5). Critical items are marked \*.

| Package | Wks | Depends on | Effort | Owner | Risk |
|---|---|---|---|---|---|
| \*Identity, consents, device binding, recovery | 1–4 | G-L3 texts | M | code | Recovery edge cases |
| \*Nomination, destination binding, payday nudge, UPI hand-off | 2–5 | 0.4 | M | code | App variance |
| \*Evidence capture, review console, global dedupe, retention jobs | 3–7 | G-V | L | code | Review usability |
| \*Ledger: high-water engine, award rules, current-state model, reconciliation | 4–8 | G-R, G-L2 | L | code | Ledger errors |
| \*Randomisation service with concealed allocation | 5–7 | G-S | S | code | Low |
| \*Match and status files; portal with two roles and MFA | 6–9 | Ledger | M | code | Scope |
| Lessons and scripts; counsel copy review | 1–10 | G-L1 | M | process, vendor | Review delay |
| Growth lessons, three on-device calculators, ready-to-grow checklist and unlock (Proposed rule: the latest verified AB covers 1 month of the Emergency jar's essential costs), pilot hold-back until after T_3; counsel review of growth lessons | About 1 extra build week; placement within the build is Proposed | G-L1 | S | code, process, vendor | Copy read as advice (risk 15) |
| Monthly payday streak and progress screens, plus goal timelines and the on-track view (small; goal jars and allocation not separately estimated; see Open decisions) | 7–9 | Ledger | S | code | Low |
| Hosting, KMS, backups, restore test | 1–3, 10 | — | S | infra | Low |
| \*Code freeze, then final VAPT | 11–12 | Build | M | vendor | Late findings |
| \*Remediation and retest; no new features | 13–14 | VAPT | M | code, vendor | A redesign needs a second retest |
| \*Store submission of the retested release candidate; incident tabletop | 15–16 | Retest | S | process, vendor | Store review delay |
| \*Payroll dry run per employer using fake data | 12–14 | Files | S | process, vendor | Cut-off mismatch |
| \*Final ethics approval and public pre-registration | 12–15 | Final materials | S | vendor | Committee changes the design |

**Sequence at the end of Phase 1:** code freeze → final VAPT → remediation and retest (no new features) → store submission of the retested release candidate. If a VAPT fix needs a redesign of authentication, recovery or the ledger, a second retest is scheduled before submission, and enrolment waits for it.

**Out of Phase 1:** goal photo, OCR, the unsponsored cohort, and the free app for ineligible invitees.

**Phase 1 exit (the pre-enrolment gate):**
- the MVP flows pass acceptance testing with fake data;
- no high or critical VAPT finding is open after retest;
- counsel has signed off all copy;
- each employer has dry-run its P-Bank file and status cycle;
- ethics approval is granted and the pre-registration is public;
- the stores have approved the app;
- support, recovery and incident runbooks have been rehearsed.

---

## 6. Phase 2: pilot run (about 18 weeks)

| # | Step | Owner |
|---|---|---|
| 2.1 | 14-day enrolment window with a generic HR invite; randomise after baseline evidence is accepted. Low enrolment activates the reserve employer | process, vendor |
| 2.2 | Run three cycles | process, vendor |
| 2.3 | Safety and operations review after cycle 1, with no look at efficacy | process |
| 2.4 | Support, recovery and disputes | process |
| 2.5 | Measure cost to serve: review minutes, tickets, employer admin hours | process |
| 2.6 | Cycle-3 measurement, registered analysis, reports | process |
| 2.7 | Participation payments (arm A by default, pending G-S) in the first P-Bank run after T_3, to participants not withdrawn from the research by T_3; leavers paid in final settlement | process, vendor |
| 2.8 | Renewal proposals at the post-pilot price | process |

**Phase 2 exit:** data locked; registered analysis complete and reports delivered; participation payments made; renewal decisions recorded with their contract values; gross margin computed from measured cost to serve.

Pilot design detail is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

## 7. Phase 3: decide

The efficacy rule is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md) §1.8. The table below (plan v3 §1, amended 2026-12-21) is **applied top to bottom, and the first row that matches decides**. Every combination of results matches exactly one row.

| # | Outcome | Conditions | Decision |
|---|---|---|---|
| 1 | **Safety hold** (checked first) | Any stop event is unresolved | No Go and no extension while it is open. Resolve it within 8 weeks, then apply the rest of this table. If it can't be resolved, stop the match model |
| 2 | **Go** | Efficacy rule is Go; at least 2 of 3 employers sign renewals or expansions at or above the minimum ACV; measured gross margin at least 60% at the renewal price, counting only automation already built; no stop event unresolved | Raise the next round; run the post-results sales cycle; automate review triage and match files |
| 3 | **Inconclusive** | Efficacy rule is Inconclusive, and at least 2 renewals at the minimum ACV | One extension only: a second registered cohort at the renewing employers, same rule, sample size fixed in advance by the statistician. No efficacy claims meanwhile. If still inconclusive, treat the effect as not shown: sell the operational product without efficacy claims or stop, and the founders decide |
| 4 | **Margin hold** (confirmed by the founder 2026-12-22) | Efficacy rule is Go and at least 2 renewals at the minimum ACV, but measured gross margin is below 60% | Don't raise on these results yet. **With at least 12 months of runway:** spend up to 2 quarters cutting cost to serve (review automation first), and quote new prospects a higher price during the hold to test it; then re-measure. At 60% or more, Go. Below 60% after 2 quarters, the founders choose between a price rise and stopping, using the price-test evidence. **With less than 12 months of runway:** no hold; the founders make that choice at once, because a 2-quarter hold could itself trigger the 6-month runway stop (risk 9) |
| 5 | **Stop** | Effect ruled out; or fewer than 2 renewals at the minimum ACV, whatever the efficacy result; or G0 failed | Stop the match model. Test the paid consumer tier only if retention supports it; otherwise stop |

The post-results sales cycle is modelled in full: up to 6 months to signature plus up to 8 weeks of security review. Pitching during the pilot is upside, not a planning assumption. Ten paying employers is a financing milestone, not break-even.

---

## 8. Economics summary

All figures are modelling assumptions from plan v3 §2e. Match, starter, participation payments and on-cost are the employer's money and never appear in our revenue.

### 8.1 Steady-state employer (after the pilot, no randomisation)

| Item | Value |
|---|---|
| Enrolled staff, N | 250 |
| Price | Minimum ACV ₹15 lakh, covering up to 250 enrolled; ₹200 a month for each extra enrolled employee |
| Revenue a month | ₹1.25 lakh; ₹1.1875 lakh after 5% non-payment |
| Direct cost a month | ₹45,000 manual (₹100 per participant + ₹20,000 employer service) or ₹30,000 automated (₹40 per participant) |
| Contribution per employer | ₹73,750 manual or ₹88,750 automated a month |
| Churn and replacement | 20% of employers lost a year; ₹1.5 lakh acquisition per new logo; about ₹2,500 per employer per month at steady state |
| Contribution net of replacement | ₹71,250 manual or ₹86,250 automated a month |
| Employer's total yearly cost | ₹15 lakh ACV + an expected ₹4.5 lakh of match + on-cost (0–15% of the match, placeholder until G-L2) ≈ ₹19.5–20.2 lakh |
| Cash timing | Billed quarterly in advance on 30-day terms, GST on top. TDS deducted from our invoices comes back through tax filings **[assumption — verify]** |

### 8.2 Fixed-cost ramp F(n), ₹ lakh a month

- **Base, n ≤ 10: ₹15 lakh** (2 founders, 3 engineers, half a designer, 1 ops, 1 salesperson, tools, compliance, infra).
- **Implementation and support:** +₹1.5 lakh per block of 8 employers above 10.
- **Engineering:** +₹2.5 lakh per block of 15 employers above 10.
- **Security certification and compliance:** +₹1 lakh from 15 employers.

| n | F(n) | Contribution, manual | Contribution, automated |
|---|---|---|---|
| 10 | 15.0 | 7.1 | 8.6 |
| 20 | 21.5 | 14.3 | 17.3 |
| 25 | 21.5 | 17.8 | 21.6 |
| 30 | 25.5 | 21.4 | 25.9 |
| 35 | 27.0 | 24.9 | 30.2 |
| 40 | 27.0 | 28.5 | 34.5 |
| 45 | 31.0 | 32.1 | 38.8 |

### 8.3 Break-even

Hires come in steps, so contribution can cross F(n) and then fall back at the next hire. The plan uses the **durable** break-even: the employer count above which contribution never falls below F again.
- **Manual review:** first crossing at 38 employers, **durable at 44**.
- **Automated review:** first crossing at 25, **durable at 30**.

The practical target is to automate review before about 25 employers, for a durable break-even of about 30.

### 8.4 ACV sensitivity (durable break-even)

| ACV | Manual | Automated |
|---|---|---|
| ₹12 lakh | Not reached by 120 employers | 57 |
| ₹15 lakh | 44 | 30 |
| ₹18 lakh | 23 | 20 |
| ₹20 lakh | 20 | 16 |

₹15 lakh stays the minimum ACV, reconfirmed by the founder on 2026-12-21. G-P will show whether buyers accept it.

### 8.5 Pilot economics

- Fee hypothesis ₹2 lakh per employer, tested at ₹1.5–3 lakh.
- Direct cost per pilot ₹1.5–2.4 lakh.
- Explicit subsidy across 3 pilots: ₹1.2 lakh at a ₹2 lakh fee, or ₹2.7 lakh at ₹1.5 lakh, before build and compliance costs. Pilots buy evidence, not runway.
- Employer budget ceiling at 250 enrolled: ₹3.5 lakh plus on-cost if only arm A gets the participation payment (default pending G-S), or ₹5.0 lakh plus on-cost if all arms do. The commercial package after the pilot is match-only (detail in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §11).

### 8.6 Cash model, post-G0 (base case, ₹ lakh)

| Months after G0 | Stage | Team (FTE) | Burn a month | Stage total | Cumulative |
|---|---|---|---|---|---|
| 1 | Staffing | Conditional hires start | 8 | 8 | 8 |
| 2–5 | Phase 1, 14 weeks plus slack | Adds 3 engineers, content and QA 0.5; VAPT and retest | 12 | 48 | 56 |
| 6–10 | Phase 2, about 18 weeks | Founders, 2 engineers, 1 ops, researcher 0.25 | 10 | 50 | 106 |
| 6–10 | Pilot direct operations (all 3 pilots) | Review and support beyond the team | — | 7.2 | 113.2 |
| 11–18 | A full post-results sales and security cycle | Adds 1 salesperson | 13 | 104 | 217.2 |
| — | Contingency, 20% | | | 43.4 | 260.6 |

**G0 cash test:** at least **₹2.61 crore** of unrestricted cash at G0. Phase 0 spend comes on top: ₹28–45 lakh, funded to the ₹45 lakh delayed case, making about **₹3.06 crore** in total. Pilot fees (₹4.5–9 lakh) and renewals are excluded from the test. Each renewal at the minimum ACV would add ₹3.75 lakh a quarter from about month 11. The table is refreshed monthly with actuals.

---

## 9. Risk register

| # | Risk | Likelihood | Impact | Mitigation | Trigger |
|---|---|---|---|---|---|
| 1 | Fewer than 3 qualifying P-Bank pilots | H | Critical | Pre-G-P discovery; 400 minimum widens the ICP; reserve employer | G0 not met by W40: the Phase 3 table |
| 2 | Payroll or privacy rejects P-Bank | M | H | Payroll workshops before pricing | G-R fails: P-Slip operational pilots, a redesign, or stop |
| 3 | No evidence method passes | M | H | G-V test; PDF statements | No cash conditioned on evidence |
| 4 | Enrolment below plan | M | H | 15% buffer; HR-verified headcount; reserve employer | Projected randomised count below 350: activate the reserve |
| 5 | The match has no worthwhile effect | M | H | Mutually exclusive CI rule | Effect ruled out: stop the match model |
| 6 | Buyers reject the minimum ACV | H | H | Indicative ranges in discovery; fixed price at G-P | Fewer than 2 renewals at the minimum |
| 7 | Data breach or privacy-wall failure | L–M | Critical | Security and privacy controls; tester protocol | Any exposure: pause and notify |
| 8 | Breach of the advice boundary or dark-pattern rules | M | H | SEBI coaching matrix; locked copy | A red item found live: remove it within 24 hours |
| 9 | Runway runs out | H | H | Phase 0 funded to W40; G0 cash test of ₹2.61 crore; monthly refresh | Under 6 months of runway without meeting Go: stop or restructure |
| 10 | An employer defaults on participant payments | L–M | H | Secured funding mechanism at G0; final-settlement clause | Any missed payment: escalate under the contract and tell participants who owes what |
| 11 | The match discourages emergency withdrawals or spending a goal on its purpose | L–M | M | Copy; goal spending celebrated, never clawed back; survey item | A survey signal goes to ethics review |
| 12 | A VAPT finding needs a redesign | M | M | Code freeze; 2 weeks of reserved remediation; second retest | Enrolment waits; pilot fees refundable only for a launch failure on our side |
| 13 | Ethics rejects the design late | L | H | Pre-review before G0 | Fix and re-review before enrolment |
| 14 | Fixed cost ramps faster than employers arrive | M | H | Employer-count P&L; automate review before about 25 employers | Contribution below F(n) for 3 months after the first crossing |
| 15 | Growth content read as advice, or users move their buffer into risky investments and blame us for losses | M | H | §2c Growing money row; buffer-first unlock; G-L1 review; neutral copy | Any red item found live: remove within 24 hours; review the copy |
| 16 | Phase 4 aggregation multiplies privacy and breach impact, or the AA partner terms change | M | Critical | DPIA; security uplift; AA via a regulated partner only; covenant | Phase 4 gate fails: stay on the wedge product |
| 17 | Participants split money across goal jars, then are confused or feel cheated when the match follows total account growth (for example no match after spending one goal while H is still high) | M | M | Plain copy that the match is on the whole account, for all goals, with one cap; annual H reset; worked example in counsel-reviewed help text | Disputes or tickets about goal matching above an agreed level (Proposed) |
| 18 | Goal-based framing draws coaching towards product advice (investment, insurance or loan goals) | L–M | H | Cash savings goals only; "Goal types" row in the SEBI coaching matrix; locked copy | A red goal type or product suggestion found live: remove it within 24 hours |

Risks 15 (growing-money amendment) and 16 (all-in-one vision amendment) are plan v3's. Risks 17 and 18 are added for the multi-goal amendment and are not in plan v3 §5; they are **Proposed**.

---

## 10. Decision log

The founder accepted the 12 v2 defaults on 2026-12-20. On **2026-12-21** the founder approved every changed and new decision below and reconfirmed the ₹15 lakh minimum ACV. The same day, the founder also approved the multi-goal amendment (three rows) the growing-money amendment and the all-in-one vision amendment (last two rows). All 19 rows are decided; conditional items still depend on the gates named in them.

| Decision | v3 default | Status |
|---|---|---|
| Payout route | P-Bank for every efficacy pilot; P-Slip for operational pilots only; P-Provider out of the MVP | CHANGED, approved 2026-12-21 |
| Commercial package | Match-only. B against A is primary; C is a secondary comparison | Accepted 2026-12-20 |
| Reward basis | Growth above a high-water mark of adjusted balance, capped per cycle, no carry-forward | CHANGED, approved 2026-12-21 |
| Arm A compensation | A fixed ₹1,000 participation payment after T_3, secured. Arm A only is the default pending G-S and final registration; whether all arms get it is for the statistician and ethics reviewer. Budget ₹3.5 lakh (arm A only) or ₹5.0 lakh (all arms) per employer, plus on-cost | CHANGED, approved 2026-12-21 |
| Segment | Current-employer tenure of 3 years or less, plus self-attested total experience of 3 years or less | Accepted 2026-12-20 |
| Gross or net promise | Promise the gross amount. Show expected net only when payroll supplies an authoritative figure; otherwise a tax caveat | CHANGED, approved 2026-12-21 |
| Minimum annual contract value | ₹15 lakh, covering up to 250 enrolled | Accepted 2026-12-20; reconfirmed 2026-12-21 |
| Effect size and invitations | 20-point design; 1,930 invitations in total, at least 400 per employer, 15% buffer, reserve fourth employer | CHANGED, approved 2026-12-21 |
| Pilot fee | ₹2 lakh hypothesis, tested at ₹1.5–3 lakh; subsidy across 3 pilots (₹1.2–2.7 lakh) shown explicitly | Accepted 2026-12-20 |
| Randomisation | Mandatory for any pilot counted as efficacy evidence | Accepted 2026-12-20 |
| Nominated account | Required for the research pilot, with the share of staff it excludes measured and disclosed | Accepted 2026-12-20 |
| Funding | ₹2.61 crore unrestricted at G0, plus Phase 0 funded to ₹45 lakh (about ₹3.06 crore in total) | CHANGED, approved 2026-12-21 |
| Participant-funding mechanism | G0 requires a counsel-approved mechanism securing every participant amount without the money passing through the company | New, approved 2026-12-21 |
| Ineligible invitees | A polite decline and a consumer waiting list; no free app in the MVP | New, approved 2026-12-21 |
| Goals (multi-goal amendment) | One nominated account with many user-named goal jars; an Emergency jar by default with a 1-month-buffer suggestion; goal spending celebrated | New, approved 2026-12-21 |
| Match scope | All goals, through total account growth above H, same ₹500 cap per cycle | New, approved 2026-12-21 |
| High-water reset | At each programme-year renewal, H resets to the adjusted balance at the previous year's last accepted cutoff | New, approved 2026-12-21 |
| Growing money | Teach (growth lessons), tools (calculators that use the user's own rates) and a ready-to-grow hand-off, all in the MVP; no advice, product names, links or commissions; covenant unchanged; hand-off prompts held back in the pilot until after T_3 | New, approved 2026-12-21 |
| All-in-one vision | The destination is an all-in-one app (aggregated balances, expenses, read-only investments, wellness score, goal timelines). Savings is the wedge; the platform is Phase 4 after Go; data via a regulated AA partner; goal timelines with on-track view in the MVP | New, approved 2026-12-21 |

---

## 11. Operational runbooks

Plan v3 requires support, recovery and incident runbooks to be **rehearsed before Phase 1 exit**, and lists manual Phase 2 work (contracts, HR invite copy, reconciliation follow-up, leaver updates, PDF reports). The runbook set below groups that work. Runbooks marked *Proposed* are not named as runbooks in the plan, but cover processes the plan defines.

| Runbook | Covers | Status |
|---|---|---|
| **Support** | In-app tickets only; never phone. Copy: "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password"; dispute answers within 5 business days; ownership split (we own calculation, payroll owns payment execution, banks own UPI failures) | Required (Phase 1 exit) |
| **Recovery** | Lost device with same number (72-hour read-only, 7-day account and VPA freeze, notices); new number via old device or web form with email code and fresh statement; scripted checklist, every step logged | Required (Phase 1 exit) |
| **Incident** | Severity levels 1–3; technical founder leads, commercial founder communicates; triage within 1 hour; CERT-In, Data Protection Board, users and employers notified as required **[assumption — verify]**; severity 1 pauses matches; post-incident review within 10 business days | Required (Phase 1 exit) |
| **Growth-content review** | Counsel review and dating of every growth lesson, calculator label and ready-to-grow screen against the §2c "Growing money" row; checks for no product, fund, bank or platform names, no links, no return promises, "past returns don't guarantee future returns" and "check the platform is SEBI-registered"; any red item found live removed within 24 hours (risk 15) | Proposed |
| **Evidence review** | Queue handling, standard checks, second-reviewer flags, seeded submissions monthly, blinding to arm | Proposed |
| **Payroll cycle and reconciliation** | File generation and approval before C_{k+1}, status-file upload and parsing, the three reconciliation invariants, a gap blocks the next file, follow-up with payroll | Proposed |
| **Failed transfer and alternate account** | `failed_retry_due` retry, `alt_account_required` outreach and verification, final-settlement escalation | Proposed |
| **Beneficiary set-up and deactivation** | One-time link, employer confirmation, deactivation within 30 days of exit or account change | Proposed |
| **Leavers** | Final settlement of earned awards and participation payment; no new awards after last working day; employer link removed after 90 days | Proposed |
| **Stopping-rule review** | Cycle-1 safety and operations review with no efficacy look; pause triggers; ethics escalation | Proposed |
| **Deletion and backup restore** | Erasure requests, 35-day backup expiry, replaying the deletion log before any restore goes live. After any restore, file generation stays blocked until reconciliation against employer status records and bank references passes ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §8.1) | Proposed |
| **Account change** | The state-by-state handling of open award lines, including asking payroll to pull filed lines and the possible-takeover rule ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §6.2) | Proposed, pending G-L2 and G-L3 |
| **Research withdrawal** | Stopping research collection and use, deleting or keeping collected data per consent and ethics approval, and whether the participation payment is due; distinct from leaving the employer ([07-pilot-and-analytics.md](07-pilot-and-analytics.md) §1.13) | Proposed, pending ethics and G-L3 |
| **Employer default** | Contract escalation and plain notice to participants of what is owed and by whom | Proposed |
| **Monthly employer access report** | Producing each employer's report of its own access from the audit log | Proposed |

---

## Open decisions

1. **Margin hold** (Phase 3 row 4): confirmed 2026-12-22, with the 12-month runway condition and the price test. Still open: how much higher the test price is.
2. **Participation payment for all arms or arm A only:** G-S and final registration. Both budgets (₹3.5 lakh or ₹5.0 lakh per employer, plus on-cost) must be fundable at G0.
3. **Phase 1 vendor timing:** payroll dry runs (weeks 12–14) and final ethics approval (weeks 12–15) run alongside the VAPT and retest, as plan v3's table and corrected text now agree. Store review time is vendor-dependent; the named team's person-loaded schedule (G0 condition 5) replaces these estimates.
4. **Runbooks marked Proposed:** to be confirmed before Phase 1 exit; the account-change and research-withdrawal runbooks also wait on G-L2, G-L3 and the ethics committee.
5. **Calendar dates:** the plan fixes weeks only; real dates follow the Phase 0 start.
6. **Goal jars in the Phase 1 estimate:** plan v3's work breakdown has no separate package for goal jars, user allocation, goal states and the annual H reset. The named team's person-loaded estimate (G0 condition 5) must include them, or the founders re-plan scope.
7. **Risks 17 and 18** (multi-goal) and their triggers: Proposed; the founders confirm.
8. **Growth build week:** about 1 week and ₹3 lakh, assumed to fit in the 20% contingency; the named team's estimate (G0 condition 5) must include it.
9. **Ready-to-grow unlock rule:** Proposed (product founder and G-L1). It unlocks when the latest verified AB (AB at the last accepted cutoff) covers 1 month of the Emergency jar's essential costs, never on the unverified jar split.
10. **Later roadmap, not decided:** fee-only, SEBI-registered investment advice after the pilot. **Proposed (not yet decided)** and exploratory only; it would need its own registration, regulatory gate and a founder decision, and the covenant (no commissions) would still apply.
11. **AA balances for verification: decided, yes (2026-12-21).** Verified AA balances replace statement uploads for consenting pilot users, which would remove most of the forgery risk. It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned. Still open: partner selection must start early in Phase 0, and the added work is not yet estimated. Only regulated financial-information users can receive AA data **[assumption — verify]**.
12. **Phase 4 scope, budget and a licence of our own** (for example SEBI investment-adviser registration): not decided; see [09-vision-and-platform.md](09-vision-and-platform.md).
