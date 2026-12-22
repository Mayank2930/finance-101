# 07. Pilot design and product analytics

The pre-registered efficacy pilot that decides whether the employer match works, and the product analytics and employer reporting that sit alongside it.

Source: plan v3 §2f (pre-registered pilot), §2b (adjusted balance and evidence), §2d (reports, suppression, research data), §2e (pilot budget), §1 Phase 2 and Phase 3; exploration summary §5 (north star and metrics) and §8 (overrides).

Related: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

---

## Part 1. The pre-registered pilot

The pilot is a randomised study at three employers on the P-Bank route. It answers one question: does a 50% match on growth above a high-water mark (arm B) make more people build savings in their nominated account than the app and reminders plus a fixed participation payment (arm A)? Its result drives the Phase 3 decision in [08-delivery-roadmap.md](08-delivery-roadmap.md).

Randomisation is mandatory for any pilot counted as efficacy evidence. Every efficacy employer uses P-Bank, because only P-Bank's identifiable credits let us exclude employer money from the balance ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §2).

### 1.1 Eligibility

A participant must have:
- current-employer tenure of 3 years or less (HR-verified);
- self-attested total full-time experience of 3 years or less;
- age 18+;
- a savings account in their own name that is not the salary account;
- consent, and accepted baseline evidence.

Employers give aggregate eligible headcount by pay band. Invitees who don't qualify get a polite decline and can join a waiting list for a later consumer launch. They don't get a free app in the MVP.

**Generalisability.** We report the share of invitees excluded for lacking a second account. Requiring one is a research rule only.

### 1.2 Arms

Individual randomisation at **A:B:C = 2:2:1**, stratified by employer and by 4 self-reported take-home pay bands.

| Arm | What the participant gets |
|---|---|
| **A** | The app and payday reminders, plus a **fixed participation payment of ₹1,000**. Paid in the first P-Bank run after T_3, whatever the participant saved, provided they haven't withdrawn from the research (see §1.13). Leavers receive it in final settlement |
| **B** | The app and reminders, plus a 50% match on growth above the high-water mark, capped at ₹500 a cycle. This is the default commercial package |
| **C** | B, plus a ₹500 starter in the first payroll after enrolment |

**Why a fixed payment.** Plan v2's waitlist matched arm A's saving *after* T_3, which gave arm A a reason to hold off saving during the trial. A fixed amount, named in the consent and the registration, removes that reason. An expected unconditional payment can still have a small income effect, so the amount and timing are fixed before registration and not changed afterwards.

**Open question for the statistician and ethics reviewer:** whether every arm gets the same participation payment.
- Paying all arms keeps everything except the match equal, but adds about ₹1.5 lakh per employer.
- Paying arm A only is cheaper and still removes the delay incentive, but gives arm A a small cash difference.

Paying **arm A only is the default pending G-S and final registration**; paying all arms is the alternative. Eligibility is configurable per arm in the rule version, so either can run without a code change ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §4).

**Award types.** The commercial package is match-only. The pilot has three award types: match (arms B and C), starter (arm C) and participation payment (arm A by default). Leavers are paid what they are owed in final settlement.

**Growth features in the pilot (plan v3 growing-money amendment).** Every arm gets the growth lessons and the calculators equally, so they don't differ between arms. The ready-to-grow path unlocks, under a Proposed rule (product founder and G-L1), when the latest verified AB (at the last accepted cutoff) covers 1 month of the Emergency jar's essential costs. It never depends on the unverified jar split. The **"ready to grow" prompts stay off for research participants until after T_3**, so moving money out to invest can't depress the measured outcome. The registration discloses this hold-back, and the statistician confirms it at G-S. Money moved out to invest is an ordinary withdrawal ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §10).

### 1.3 Allocation

- The independent statistician generates **permuted blocks of 5 and 10 within each stratum** before enrolment.
- The app reveals an assignment only **after baseline evidence is accepted**, and every reveal is logged.
- Reviewers don't see arm labels. Under P-Bank the employer credits reveal the arm anyway, so blinding is partial, and the report says so.

### 1.4 Windows

- Enrolment runs for **14 days starting the day after a payday**, so every participant sees exactly three paydays.
- The baseline is the balance on bank-generated evidence captured during onboarding.
- Cutoffs T_1, T_2 and T_3 follow the cycle timeline (T_k = P_k + 7 days; see [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §3). T_3 falls about 83–96 days after enrolment.
- T_3 evidence is accepted until T_3 + 14. After that the outcome counts as missing.

### 1.5 Flow of the pilot

```mermaid
flowchart TD
    INV["HR invite to eligible staff"] --> ENR["14-day enrolment window (starts day after payday)"]
    ENR --> ELIG{"Eligible? (tenure, experience, 18+, second account, consent)"}
    ELIG -->|"No"| DEC["Polite decline and consumer waiting list"]
    ELIG -->|"Yes"| BASE["Baseline evidence accepted"]
    BASE --> RAND["Concealed randomisation (blocks of 5 and 10 per stratum)"]
    RAND --> ARMA["Arm A: app, reminders, ₹1,000 participation payment (default pending G-S)"]
    RAND --> ARMB["Arm B: app, reminders, 50% match capped ₹500 a cycle"]
    RAND --> ARMC["Arm C: arm B plus ₹500 starter"]
    ARMA --> CYC["Three cycles: T_1, T_2, T_3"]
    ARMB --> CYC
    ARMC --> CYC
    CYC --> T3["T_3 evidence accepted until T_3 + 14"]
    T3 --> LOCK["Data lock"]
    LOCK --> AN["Registered ITT analysis, B vs A"]
    AN --> DIFF{"Submission rates of B and A differ by more than 10 points?"}
    DIFF -->|"Yes"| LEE["Go also needs Lee lower bound above 0"]
    DIFF -->|"No"| RULE["Apply decision rule"]
    LEE --> RULE
    RULE --> GO["Efficacy Go"]
    RULE --> INC["Efficacy Inconclusive"]
    RULE --> OUT["Effect ruled out"]
    GO --> P3["Phase 3 table, applied top to bottom with safety hold first"]
    INC --> P3
    OUT --> P3
    T3 --> PAYA["Participation payment in first P-Bank run after T_3, if not withdrawn by T_3"]
```

### 1.6 Primary outcome

**AB at T_3 minus AB at baseline is at least ₹1,500.** AB (adjusted balance) excludes identified employer credits ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §4). The threshold is to be confirmed from discovery data before registration.

The primary outcome is a balance measure and doesn't use the high-water mark H, so the payment rule can't distort it. In withdraw-and-rebuild cases the outcome and the award can differ; the analysis reports how often.

**Unchanged by the multi-goal amendment.** The primary outcome still measures total adjusted-balance growth in the nominated account, across all goals together. Goal jars are user-declared labels and are never verified, so goal-level data is **exploratory only** and never enters the primary or secondary analysis. The annual H reset doesn't affect the pilot, which runs inside one programme year.

### 1.7 Controlling estimand and analysis

| Element | Specification |
|---|---|
| Contrast | B against A |
| Estimand | Intention-to-treat (ITT) risk difference. Missing T_3 evidence counts as not achieved |
| Estimator | Linear probability model with arm and stratum fixed effects, HC2 robust errors and a 95% CI |
| Sensitivity | Multiple imputation; Lee bounds for the effect among people who submit evidence |

**Where the analysis runs (Proposed, named at G-S).** The regression, imputation and Lee bounds need row-level data, but there is never a row-level download. Instead:
- a **data steward**, an independent named person at the reviewing institution or the statistician, holds the linking key;
- a **controlled research workspace** in India runs approved analysis code against row-level pseudonymous data;
- only reviewed aggregate outputs leave the workspace.

### 1.8 Decision rule (registered; the statistician to confirm)

The outcomes are **mutually exclusive**:
- **Go:** the lower 95% CI bound for B − A is above 0, **and** the point estimate is at least 7 ITT points.
- **Effect ruled out:** the upper 95% CI bound is below 7 ITT points.
- **Inconclusive:** anything else.

Any Go result has an upper bound above 7, so it can't also be ruled out.

At the planned sample the point-estimate condition doesn't bind. Clearing zero already needs an estimate above about 9.5–10 points (1.96 × SE, with SE about 4.8–5.1 points). The condition starts to matter only above about 257 per arm. It exists so that a larger extension cohort can't turn a commercially small effect into a Go.

**This is the efficacy rule only.** It feeds the Phase 3 decision, which also weighs safety, renewals and gross margin. The Phase 3 table is applied top to bottom and the first matching row decides: Safety hold (checked first), Go, Inconclusive, Margin hold (Proposed default; founder to confirm), Stop. An efficacy Go with an unresolved stop event, or with margin below 60%, is not a Phase 3 Go. See [08-delivery-roadmap.md](08-delivery-roadmap.md) §7.

### 1.9 Differential-submission rule

If B and A evidence-submission rates differ by **more than 10 points**, Go also requires the **Lee lower bound** for the effect among people who submit evidence to be above 0. This assumes that being matched doesn't make anyone *less* likely to submit (monotonicity), which the statistician must confirm. "Effect ruled out" is unchanged.

### 1.10 Secondary and exploratory outcomes

**Secondary (Holm-adjusted):**
- C against A on the primary outcome;
- any positive growth at T_1;
- the amount of AB growth at T_3, winsorised at the 99th percentile.

**Exploratory:**
- regressivity, through take-up, qualifying contributions and treatment effects by pay band;
- C against B;
- drawdown and rebuild events;
- how often the payment rule and the outcome measure diverge;
- estimates for each employer;
- survey items on borrowing in order to save and on feeling pressured;
- goal behaviour, using user-declared data only (Proposed, to be added to the registration as exploratory): goals created by type (emergency or custom), goals reached, and whether people build an Emergency jar first when it is suggested but not required;
- growth engagement (Proposed, to be added to the registration as exploratory): growth lessons completed and calculators used by type, compared across arms. Ready-to-grow events are only possible after T_3, so they are reported descriptively after the primary analysis and never feed it.

### 1.11 Power and invitations

The table is plan v3's; it is to be replaced at G-S by the statistician's simulation, using Phase 0 headcounts, conversion and employer-level variation.

| Step | Value |
|---|---|
| Arm-A rate among those who submit evidence | 20% (to be replaced with discovery data) |
| Behavioural effect to detect | +20 points |
| ITT rates after 80% evidence submission × 90% retention | 14.4% vs 28.8% |
| n per arm at 80% power, two-sided α 0.05 | 125 (124.3) |
| Plus 10% for employer differences | 140 per arm in A and B; 70 in C; 350 randomised |
| Power of the Go rule at 140 per arm (true effect 14.4 ITT) | About 84%. False Go when there is no effect: 2.5% |
| Plus a recruitment buffer of at least 15% | **405 randomised** |
| Invited to randomised: 70% self-attest × 40% enrol × 75% finish onboarding = 21% | **1,930 invitations in total** |

**Sensitivity to conversion.** 1,930 invitations give 405 randomised at 21% conversion, 367 at 19% and 347 at 18%. The design tolerates conversion down to about 18%. Below that, the reserve employer is activated.

**Invitation requirement** (replaces v2's 560 quota):
- **Total:** at least 1,930 invitations across the efficacy employers.
- **Per-employer minimum:** 400 invitations, backed by HR-verified tenure-eligible headcount.
- **Reserve:** a fourth P-Bank employer, signed or with a dated decision at G0, activated if randomised numbers fall short.

**What this implies for the ICP.** If about half of staff have 3 years' tenure or less **[assumption — verify]**, the 400 minimum needs roughly 800 staff. The three employers together need about 3,860 staff. One large firm and two mid-sized ones works.

**If invitations fall short:** activate the reserve employer; turn the experience self-attestation into a subgroup flag instead of a filter; or accept lower power and disclose it. **The decision rule doesn't change.**

### 1.12 Stopping rules

Pause enrolment or matches if any of these happen:
- any individual financial data is exposed;
- individual data is disclosed without authorisation, or employer staff outside authorised payroll roles get access to it (our authorised reviewers are not a trigger);
- 2 or more credible reports of pressure to enrol;
- more than 2% of award lines in a cycle are wrong;
- 10% or more of surveyed participants say they borrowed to save, which goes to ethics review.

**The pilot never stops early because the match appears to be working.** A safety and operations review after cycle 1 applies these rules with no look at efficacy (Phase 2 step 2.3).

### 1.13 Ethics

- **Review:** an institutional ethics committee or IRB at a university or research institute that agrees in writing to review a commercially funded study. Pre-review happens before G0 (gate G-S); final approval comes in Phase 1.
- **Registration:** on a public registry such as AEA or OSF before enrolment. Registration is not ethics approval.
- **Consent:** separate research consent explains randomisation, the participation payment, and that payroll can work out a participant's arm from the award lines.
- **Leaving the employer:** participants who leave keep the awards they have earned and any participation payment due, paid in final settlement. Leaving the employer is not withdrawal from the research.
- **What employers see:** suppressed aggregate reports only, with a minimum cell size of 25 (§2.4). Pay-band results are pooled across employers.

**Research withdrawal. Proposed default, decided by the ethics committee and G-L3; still uncertain.**
- Withdrawal stops all future research collection and use.
- Data already collected stays in the pseudonymised research set only if the consent said so and the ethics committee approves. Otherwise it is deleted and the linking key destroyed.
- The participation payment becomes due at T_3 to participants in an eligible arm who are still randomised and haven't withdrawn on that date. A participant who withdraws before T_3 is not paid. A participant who leaves the employer before T_3 without withdrawing is paid in final settlement.

The consent copy, the award state model, the support scripts and the retention jobs all use this same rule.

### 1.14 Pilot budget

Per employer at 250 enrolled at 2:2:1, all secured by the participant-funding mechanism ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §11):
- **arm A only (default pending G-S):** arm A 100 × ₹1,000 = ₹1.0 lakh; arm B 100 × ₹1,500 maximum match = ₹1.5 lakh; arm C 50 × ₹2,000 = ₹1.0 lakh; total **₹3.5 lakh plus on-cost**;
- **all arms (alternative):** the same plus ₹1,000 for each of the 150 participants in arms B and C, total **₹5.0 lakh plus on-cost**.

---

## Part 2. Product analytics

Product analytics measures whether the product is working for users and employers day to day. It is separate from the research analysis, which runs on pseudonymised data in a separate store with no row-level download (plan §2d).

### 2.1 North star

**Proposed (not yet decided); the founders decide.** Plan v3 does not decide the north star. The candidate, from the exploration summary §5 as revised in §8, is:

> **Users with a verified contribution streak into their nominated account**, tracked as four separate stages: buffer created → time it lasted → drawdown → rebuilt.

Only **verified** contributions would count, meaning growth shown on accepted bank-generated evidence. Since the multi-goal amendment the streak covers saving for every goal, because it is measured on the whole nominated account. The four stages still describe the emergency buffer, the suggested first goal; goals reached are tracked as their own KPI (§2.2).

**Two different streaks (Proposed).** They must not be confused:
- the **habit streak** is what the app shows. It is self-reported and updates when the user taps "Done" after a payday save;
- the **verified contribution** metric is analytics only. It updates when evidence is accepted for a cutoff. Using the fund in a real emergency is success, not failure, and we never ask users to justify a withdrawal. Net financial improvement stays a research outcome until we have data that can verify it.

### 2.2 KPI definitions

Definitions below turn the exploration-summary metrics into measurable terms. Where plan v3 does not fix the definition, it is **Proposed (not yet decided)**.

| Metric | Definition | Status |
|---|---|---|
| **North star: verified contribution streak** | Participants whose accepted evidence shows ΔAB > 0 (AB at this cutoff minus AB at the previous accepted cutoff) in consecutive cycles, counting one flex month every six months. ΔAB is not G_k, which is measured against H | Proposed |
| Habit streak (UI) | Consecutive paydays with a self-reported "Done", with one flex month every six months and no loss alerts. Not a verified metric | Proposed |
| Stage 1: buffer created | Participants whose AB first reaches 1 month of their chosen essential costs | Proposed |
| Stage 2: time it lasted | Days from buffer created until AB first falls below that level | Proposed |
| Stage 3: drawdown | A cycle where AB falls (a withdrawal). Counted, never questioned | Proposed |
| Stage 4: rebuilt | After a drawdown, AB returns to its previous high (H) | Proposed |
| Savings rate | Verified ΔAB per cycle as a share of self-reported take-home pay band midpoint, reported in aggregate only | Proposed |
| % with 1 and 3 months covered | Share of active participants whose AB covers 1 month and 3 months of chosen essential costs | Exploration §5 |
| Recurring saves active after 90 days | Share of participants with a reported or verified save in the third cycle | Exploration §5 |
| Change in high-cost debt | Tracked separately, by survey only | Exploration §5 |
| Goals reached per participant | Goals marked reached (user-declared, never verified or questioned) ÷ active participants, per period. Counts only, no amounts | Proposed (multi-goal amendment) |
| Goal take-up | Share of participants with at least one goal beyond the default Emergency jar; share who reach a 1-month Emergency buffer before another goal | Proposed, exploratory |
| Goals on track | Share of active dated goals shown as "on track" or "ahead" (versus "behind") at month end. The status is worked out on the user's own recent saving and shown in the app only, never as an alert. Counts only | Proposed (all-in-one vision amendment; MVP) |
| Ready-to-grow reach | Share of eligible active participants (latest verified AB, at the last accepted cutoff, covers 1 month of the Emergency jar's essential costs, never judged on the unverified jar split; for research participants, only after T_3) who unlock the ready-to-grow path, and share who view its checklist. Counts only; we never learn whether or where anyone invests | Proposed (growing-money amendment) |
| Growth learning | Growth lessons completed per active participant; calculator uses by type | Proposed, exploratory |
| Lesson → action within 7 days | Share of lesson completions followed by a save or plan change within 7 days | Exploration §5 |
| Invite-to-randomised conversion | Randomised ÷ invited, per employer | Plan §2f |
| Evidence submission rate | Cycles with accepted evidence ÷ cycles due, per arm | Plan §2f |
| Cost to serve | Review minutes per submission, tickets per participant, employer admin hours | Plan §1 step 2.5 |

The exploration-era "early withdrawals that weren't emergencies" metric is **dropped**: measuring it would mean asking why someone withdrew, and we never question withdrawals. If needed, an optional periodic survey that is never triggered by a withdrawal can ask general questions about how the fund was used (Proposed).

**Guardrails** (exploration §5): nudge opt-outs, reward cost per rupee still saved, complaints, and breaches of the advice boundary. Operational guardrails from plan v3: award-line error rate (stop at more than 2% in a cycle), review-queue age, reconciliation gaps and payout failures.

### 2.3 Analytics event taxonomy

**Status: Proposed (not yet decided).** The plan fixes the privacy rules; the event list is a proposal for the build team.

**PII rule (binding, from plan §2d and §4):**
- No amounts, balances, names, phone numbers, emails, account numbers, IFSCs, VPAs or free text in any analytics event, log or metric.
- **Goal names never leave the goal record.** They are user-written free text and personal data: never in analytics, never sent to the employer, never sent to any model. Goal events carry the goal type (emergency or custom) only. Goal targets and allocations are amounts, so they stay out too.
- Actors are identified by pseudonymous IDs only. Employer ID is allowed.
- No arm label in product analytics (Proposed): arm stays in the research store so dashboards can't unblind reviewers.
- **Award-derived events** (anything carrying `award_type` or award state) reveal the arm, so they live only in the ledger and research store, visible to ledger and research roles, and never on reviewer dashboards (Proposed).
- **Eligibility events** carry only eligible or ineligible, with no reason detail (Proposed).
- Pay band is not sent with product events (Proposed); pay-band analysis uses the research store.
- No ad SDKs. Analytics data is personal data and follows the retention schedule.

**Phase 4 data stays out.** From Phase 4 (after a Phase 3 Go; see [09-vision-and-platform.md](09-vision-and-platform.md)), aggregated balances, transactions, expense categories and investment holdings from Account Aggregator data **never enter product analytics**, not even as counts derived per person. Any Phase 4 analytics need their own DPIA and G-L3 decision (Proposed).

**Data flows (Proposed; G-L3 decides; mirrored in [05-security-privacy.md](05-security-privacy.md)):**

| Flow | Data | Where | Access | Retention and deletion |
|---|---|---|---|---|
| Product analytics | Events above, pseudonymous IDs, no amounts, names or arm | First-party, stored in India; no third-party analytics vendor in the MVP | Product and ops roles | 13 months; deleted with the account |
| Award-derived events | Award type and state changes | Ledger and research store, India | Ledger and research roles only | With the ledger; research copy per the approved period |
| Consumer waiting list | Email or phone, consent timestamp | India | Ops | Deleted on request or 24 months after last contact |
| Research data | Pseudonymised row-level data; linking key held by the data steward | Controlled research workspace, India | Approved analysis code only; reviewed aggregate outputs leave | The approved period; withdrawal rule in §1.13 |

| Event | Trigger | Properties |
|---|---|---|
| `invite_opened` | Employer link or code opened | employer_id, channel |
| `signup_completed` | Phone login and code verified | employer_id |
| `eligibility_checked` | 18+, work email and experience self-attestation answered | result (eligible, ineligible) |
| `waitlist_joined` | Ineligible invitee joins consumer waiting list | — |
| `consent_changed` | Any of the four consents granted or withdrawn | consent_type (terms, sponsorship, research, notifications), action |
| `employer_view_screen_seen` | "What your employer sees and never sees" shown | — |
| `account_nominated` | Nomination submitted | method (account_ifsc, vpa) |
| `account_verified` | Name match and binding passed or failed | result, failure_code |
| `account_change_requested` | User starts an account or VPA change | — |
| `baseline_evidence_submitted` | Baseline statement uploaded | file_type |
| `baseline_evidence_reviewed` | Reviewer decision | result (accepted, rejected, flagged), reason_code |
| `allocation_revealed` | Arm revealed after baseline accepted | — (arm in audit log and research store only) |
| `plan_set` | Plan amount preset and reminder preference chosen (payday itself comes from the employer pay calendar) | preset_id (not the amount), reminder_set (true, false) |
| `payday_nudge_shown` | Local payday notification fires at the reminder preference | cycle |
| `payday_nudge_action` | User taps a choice | choice (move, half, skip) |
| `upi_handoff_opened` | App opens UPI app or shows copy details | platform |
| `save_reported` | Return from UPI app | outcome (done, failed, later) |
| `cycle_evidence_submitted` | Cycle statement uploaded | cycle, late (true, false) |
| `cycle_evidence_reviewed` | Reviewer decision | cycle, result, reason_code |
| `award_state_changed` | Ledger state transition. **Ledger and research store only**, not product analytics | cycle, award_type, from_state, to_state |
| `milestone_reached` | AB reaches 1 or 3 months of costs | milestone |
| `goal_created` | User creates a goal jar (the default Emergency jar counts) | goal_type (emergency, custom). Never the name, target or date |
| `goal_reached` | User marks a goal reached, for example after spending it on its purpose | goal_type |
| `goal_archived` | User archives a goal without reaching it | goal_type |
| `goal_timeline_set` | User adds, changes or removes a goal's target date | goal_type, action (added, changed, removed). Never the date or target |
| `goal_status_changed` | A dated goal's on-track status changes in the app | goal_type, from_status, to_status (on_track, behind, ahead). Never dates or amounts |
| `on_track_view_opened` | User opens a goal's on-track plan | goal_type |
| `allocation_updated` | User changes how the balance is split across jars | jar_count. No amounts (Proposed) |
| `growth_lesson_completed` | User finishes a growth lesson (inflation, compounding, FDs and RDs, mutual funds and SIPs, risk, checking SEBI registration) | lesson_id, language |
| `calculator_used` | User runs an on-device calculator | calculator_type (inflation, compounding_sip, goal_need). Never inputs, rates or results; calculator inputs stay on the device (Proposed) |
| `ready_to_grow_unlocked` | The latest verified AB (at the last accepted cutoff) covers 1 month of the Emergency jar's essential costs and the path unlocks (for research participants, only after T_3). Never based on the jar split | — |
| `ready_to_grow_viewed` | User opens the ready-to-grow checklist | — |
| `habit_streak_updated` | Self-reported habit streak extended, flexed or reset | status |
| `verified_contribution_recorded` | Evidence accepted showing ΔAB > 0 | cycle |
| `drawdown_detected` | AB falls between cycles | cycle |
| `rebuild_detected` | AB returns to previous high | cycle |
| `lesson_started` / `lesson_completed` | Lesson opened or finished | lesson_id, language |
| `coach_flow_completed` | Scripted coach flow finished | flow_id, button_id |
| `notification_settings_changed` | Opt in or out of nudges | setting, value |
| `support_ticket_opened` | In-app ticket created | category |
| `dispute_opened` / `dispute_resolved` | Award dispute raised or answered. Ledger and research store only | cycle, owner (calculation, payroll, bank), days_open |
| `deletion_requested` / `deletion_completed` | Erasure request lifecycle | — |
| `survey_submitted` | Survey answered | survey_id (answers held in research store) |

### 2.4 Employer reporting

**Who sees what at the employer:**
- **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
- **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus a one-time account number and IFSC at beneficiary set-up. Consent explains that payroll can work out a participant's arm from award lines.
- **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.

**Fixed report schema, defined before build.** The final controls are a **G-L3 requirement**, not an option:
- **Fixed cohorts** (enrolment wave) and **monthly time buckets**. No ad-hoc filters and no overlapping cuts.
- **Counts only.** No rupee totals per employer below programme level. The programme-level award total is shown only to the payroll approver.
- **Minimum cell of 25 plus complementary suppression**, so a suppressed cell can't be worked out from the totals.
- **Month-on-month differencing protection:** a change smaller than 25 between periods is suppressed, or the series is reported with a lag.
- **Pay-band results are pooled across employers**, never reported per employer.
- **Automated derivability tests in CI** check that no suppressed value can be derived from the published cells.
- Each employer gets a **monthly report of its own access** (from the audit log).
- Reports are delivered as PDFs in Phase 2 (manual).

**Proposed (not yet decided) report contents, all as counts:** invited, enrolled and active; evidence submissions; participants reaching 1 and 3 months of costs; goals reached (a programme-level count under the same suppression rules, never goal names, and never goal types per person); award lines by state group (awarded, paid, outstanding); support and dispute volumes; and, after data lock, the registered B vs A result for the pooled study.

If HR ever needs an individual enrolment list, that is a new decision for G-L3 and the contract; it is not part of the current design.

---

## Open decisions

1. **Participation payment for all arms or arm A only:** G-S and final registration (default arm A only; budget ₹3.5 lakh or ₹5.0 lakh plus on-cost).
2. **Research-withdrawal rule** (§1.13): ethics committee and G-L3; still uncertain.
3. **Data steward and research workspace** (§1.7): named at G-S.
4. **North star, streak and KPI definitions** (§2.1–2.2): Proposed; the founders decide.
5. **Analytics and waiting-list data flows and retention** (§2.3): Proposed; G-L3 decides.
6. **Employer report schema and suppression controls** (§2.4): G-L3 requirement, to be fixed before build.
7. **Primary-outcome threshold (₹1,500) and power inputs:** confirmed from discovery data and the statistician's simulation before registration.
8. **Monotonicity assumption** for the Lee-bound rule: the statistician confirms.
9. **Goal analytics** (`goal_*` events, goals-reached KPI, goal counts in employer reports): Proposed; G-L3 confirms that goal types and counts may be processed, and the statistician decides whether goal measures go into the registration as exploratory.
10. **North-star stages under multi-goal:** whether "buffer created" should stay tied to the Emergency jar or become "first goal reached"; the founders decide.
11. **Ready-to-grow hold-back** (§1.2): disclosed in the registration; the statistician confirms it at G-S. The growth KPIs and events (§2.2–2.3) are Proposed; G-L3 confirms that keeping calculator inputs on the device and recording type-only events is enough.
12. **Ready-to-grow unlock rule:** Proposed; the product founder and G-L1 decide (latest verified AB covers 1 month of the Emergency jar's essential costs).
13. **Growth content boundary:** G-L1 confirms that lessons, calculators and the hand-off stay outside SEBI's investment-adviser and research-analyst rules **[assumption — verify]**.
14. **AA balances for verification (decided 2026-12-21; design open):** verified AA balances replace statement uploads for consenting pilot users. It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned. The statistician must agree before registration, and in particular must decide whether mixing AA-verified and statement-verified participants needs stratification or a sensitivity analysis, and whether it changes evidence-submission rates between arms (the differential-submission rule). Counsel must also agree. The primary outcome itself (AB growth) doesn't change.
15. **Goal-timeline KPI and events** (§2.2–2.3): Proposed; G-L3 confirms.
