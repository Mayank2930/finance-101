DOCUMENTATION REVIEW (product docs, not code). Cite file and section heading (no path:line needed). Severity
blocker/major/minor/nit. Each finding needs what is wrong, why it matters, and the exact fix. Say "uncertain" where you are.

This is a standalone personal venture (ignore any GiftBrandz context in the shared instructions). Below are the APPROVED
plan v3 (the source of truth) and nine product docs written from it by four separate writers. Review the docs for:
1. Contradictions with plan v3: numbers, rules, states, gates, roles, routes (P-Bank / P-Slip / P-Provider), arms, the
   high-water-mark rule and worked examples, the decision rule, the covenant wording.
2. Contradictions BETWEEN the docs (e.g. architecture entities vs ledger states vs journeys vs analytics events).
3. Things presented as decided that plan v3 leaves open, and that are not labelled "Proposed (not yet decided)".
4. Legal/regulatory claims stated as fact without the **[assumption — verify]** tag.
5. Diagram logic: does each Mermaid diagram say the same thing as the text (they all parse; check meaning, not syntax).
6. Gaps a new engineer, designer or employer security reviewer would hit when using these docs.
7. Privacy leaks in the designs (amounts or names in analytics/logs/notifications, employer seeing individual data).

Don't re-review plan v3 itself except where a doc exposes a defect in it.
End with an ordered list of fixes, then `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.

# PLAN v3 (approved)
# Plan v3: employer-sponsored emergency-fund coach (India)

**Basis.** This plan revises plan v2 (v2 §n) after Sol's second review (R2 #n), following the orchestrator's binding triage (`prompts/revise-v3-head.md`). The orchestrator wrote it in-session on 2026-12-21 because the Kiro Planner was throttled. No new web checks were made. The six sources verified on 2026-12-19 are carried forward in §2g. Every other outside claim is tagged **[assumption — verify]** or listed in §2g with an owner and a recheck trigger. All money figures are modelling assumptions. The arithmetic was checked by script.

**Status.** Planning is incomplete on purpose. Signed opinions, the evidence test and the VAPT report cannot exist before the work runs. Two kinds of gate stop us acting early:
- **Pricing and contract gates (Phase 0):** G-L1, G-L2, G-L3, G-V, G-R, G-S and G-P. No fixed price is shown and no contract is signed before they close.
- **The pre-enrolment gate (Phase 1):** no participant is enrolled until the final VAPT has no open high or critical finding and ethics approval is granted.

The founder accepted the 12 v2 defaults on 2026-12-20. On 2026-12-21 the founder approved every changed and new decision in §6 and reconfirmed the ₹15 lakh minimum ACV.

**Changes from v2.**
- **Decision rule:** the Phase 3 outcomes are now mutually exclusive and controlled by one estimand (R2 #1).
- **Waitlist:** the conditional waitlist is replaced by a fixed participation payment for arm A (R2 #2).
- **Participant money:** all of it must be secured by a counsel-approved mechanism before enrolment (R2 #3).
- **Routes:** every efficacy pilot uses one route, P-Bank. P-Slip is for operational pilots only (R2 #4). The routes are renamed P-Slip, P-Bank and P-Provider so they can't be confused with the arms (R2 #12).
- **Reward basis:** a high-water-mark rule replaces the cycle formula, so the same money can't earn twice (R2 #5).
- **Invitations:** a total requirement with a per-employer minimum, a 15% buffer and a reserve fourth employer replace the 560 quota (R2 #6).
- **Calendar and cash:** Phase 0 has fast, base and delayed scenarios and is funded to the delayed case. After the pilot, the model covers a full sales cycle (R2 #7).
- **Economics:** an employer-count P&L with a fixed-cost ramp replaces the single break-even figure (R2 #8).
- **Privacy:** the map now covers the G-V tester panel, statement counterparties, the P-Bank beneficiary set-up and pseudonymous logs (R2 #9).
- **Payments:** one formal current-state model, and an earned award can no longer lapse by default (R2 #10).
- **Phase 1:** ethics pre-review and an app-store check move before G0. Phase 1 ends with code freeze, then VAPT, then remediation and retest, then submission. The free app for ineligible invitees is dropped (R2 #11).
- **Minor fixes** as listed in R2 #12.

## 1. Phases and exit criteria

Owner types:
- **process:** founders, ops and sales.
- **code:** our engineering.
- **infra:** cloud setup we configure.
- **vendor:** advisers, employer payroll and finance, banks, UPI apps, app stores, the VAPT firm, the statistician and the ethics committee.

The company does not control vendor steps. For those, the plan sets deadlines and fallback branches.

### Phase 0: gates and demand test (22–40 weeks; no production build)

Throwaway test harnesses are allowed (step 0.4). No production code is written before G0.

| # | Step | Why | Risk | Effort | Owner |
|---|---|---|---|---|---|
| 0.1 | Board policy adopting the covenant word for word: "Revenue comes only from transparent employer or consumer service fees. We never sell user data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission." It can change only by a recorded founder resolution | Blocks drift towards referral fees | Low | S | process |
| 0.2 | ICP and target list: tech or services firms with monthly payroll, a fixed input cut-off, a named benefits owner, and at least 400 HR-verifiable staff with 3 years' tenure or less (§2f). About 40 targets to reach 20 qualified pitches. Ask each for aggregate tenure and headcount | Fixed denominator for G0; tests whether enough firms are large enough | Few firms qualify | S | process |
| 0.3 | Engage advisers in week 1: regulatory, tax and employment, privacy, statistician, ethics committee | Opinions come before pricing | Slow or adverse opinions | M | vendor |
| 0.4 | Interim tester-panel protocol (§2d), then a throwaway UPI harness on that panel: Android intent, iOS hand-off, paying to account number and IFSC, self-transfer, statement download, and the destination-binding test (§2b) | Habit loop; binding the destination | Intents to personal VPAs blocked **[assumption — verify]** | S | code, process |
| 0.5 | Adversarial evidence test (§2b), run only under the approved tester protocol | Gate G-V | No method passes | M | process, vendor |
| 0.6 | Payroll and finance workshops with at least 3 prospects, using no participant data: beneficiary set-up and deactivation, narration, timing against cut-off, payslip treatment, final settlement, ring-fencing the budget | G-R and the funding mechanism need real answers | Prospects decline the time | M | process, vendor |
| 0.7 | 20–30 discovery interviews with no statements collected: second-account ownership, banks and apps used, saving amounts, statement comfort, baseline saving rate, invite-to-onboard conversion intent | Power inputs; test matrix; exclusion rate | Skewed sample | M | process |
| 0.8 | Non-binding commercial discovery from week 4: problem interviews with benefits leads, and indicative ranges labelled "indicative, not an offer". Security-pack review from week 8 using draft pack v0.2 | Starts procurement clocks before G-P without fixed offers | Prospects treat ranges as offers | M | process |
| 0.9 | Statistician runs the power simulation (§2f). The ethics committee pre-reviews the full protocol, consent and participation payment | Gate G-S | Availability; design changes | M | vendor |
| 0.10 | App-store finance-policy feasibility check for both stores | Avoids a Phase 1 rejection | Policy blocks a flow **[assumption — verify]** | S | process |
| 0.11 | Fix prices, the order form, MSA and DPA templates and the funding mechanism (§2e). Finish pack v1 (§2d) and the pitch kit | Gate G-P | Price rejected | M | process |
| 0.12 | Qualified pitches and signatures. A pitch is qualified when a budget-holding benefits lead sees the fixed price, the match terms, the privacy terms and an order form | Demand gate (ES §8) | Long cycles | L | process |
| 0.13 | Raise funds to meet the G0 cash test (§2e). Line up named engineers with offers conditional on G0, and have them produce a person-loaded Phase 1 estimate | Phase 1 starts once the team is staffed | Raise slips | M | process |

**Gates.** Weeks count from the start of Phase 0. A late gate delays pricing and signatures, and its criteria never relax.

| Gate | Due | Closes when | If it fails |
|---|---|---|---|
| G-L1 Regulatory | W10 | Written opinion meets §2c, including the participant-funding mechanism | Redesign the affected flows; re-gate |
| G-L2 Tax and employment | W10 | Route-specific opinion meets §2c, including what happens to earned amounts that can't be paid and to leavers | No approved route means no contracts |
| G-L3 Privacy | W10 | Opinion meets §2c; the role table and DPA template are approved. The interim tester protocol is approved earlier, by W4 | Fix the data flows; re-gate |
| G-V Verification | W12 | One evidence method passes the §2b threshold, and the high-water rule and destination binding pass their tests | No cash conditioned on evidence and no "verified" claims. Founders choose between a flat employer contribution, waiting for Account Aggregator access through a regulated partner, or stopping |
| G-R Route | W12 | After G-L2, G-L3, 0.4 and 0.6, P-Bank is approved by tax, privacy and at least 3 prospect payroll teams | No efficacy study as designed (§2a). Founders choose between operational pilots on P-Slip, a redesign or stopping |
| G-S Statistics and ethics | W14 | Simulation signed off; ethics pre-review has no unresolved objection | Fix the design |
| G-P Pricing | W14 | Prices, templates and the funding mechanism reflect the G-L, G-R, G-V and G-S outputs | No fixed offers until fixed |

**G0 scenarios.** v2 assumed signatures by week 24. From G-P (W14), signature takes 3–6 months plus 4–8 weeks of security review (v2 §1). Starting discovery and security review before G-P (step 0.8) overlaps part of that.

| Scenario | Assumption | G0 week | Phase 0 cost |
|---|---|---|---|
| Fast | Pre-G-P discovery and security review mean signature about 8 weeks after G-P | W22 | ₹28 lakh |
| Base | 16 weeks after G-P | W30 | ₹36 lakh |
| Delayed (hard stop) | 26 weeks after G-P | W40 | ₹45 lakh |

Phase 0 cost is about ₹4 lakh a month of team and tools, plus about ₹8 lakh of one-off spend on advisers, the tester panel and the evidence test. Phase 0 is funded to the delayed case. If G0 is not met by W40, the outcome is "G0 failed" (§1 Phase 3).

**Exit (G0).** All five conditions must hold:
1. **Three efficacy pilots are signed on P-Bank.** Each fee has cleared and is non-cancellable except for a launch failure on our side, as specified. A fourth same-route employer is signed, or has a dated decision, as the reserve. An operations-only signature (P-Slip) doesn't count.
2. **Each order form commits:**
   - HR-verified eligible headcount and invitations at or above the §2f per-employer minimum, with a combined total at or above the §2f requirement;
   - randomisation;
   - budgets for match, starter, participation payments and on-cost, secured by the approved funding mechanism (§2e);
   - payroll dry-run terms.
3. **All Phase 0 gates are closed.** That includes the ethics pre-review and the app-store check.
4. **Unrestricted cash covers the post-G0 model in §2e,** including a complete post-results sales cycle. Pilot fees don't count.
5. **The named team has given a person-loaded Phase 1 estimate** of no more than 16 weeks. If it is longer, the founders re-plan the scope before spending.

### Critical path and Phase 1 work breakdown

The critical path runs:
1. Advisers engaged and the tester protocol approved (W1–4).
2. Opinions (W10).
3. Evidence test and route gate (W12).
4. Statistics, ethics pre-review and pricing (W14).
5. Signatures (W22–40).
6. G0.
7. The named team starts (target within 4 weeks).
8. Build.
9. Code freeze.
10. Final VAPT.
11. Remediation and retest.
12. Store submission and final ethics approval.
13. Payroll dry runs.
14. Enrolment.

Phase 1 is planned at 14 weeks: 10 build weeks, then 2 weeks of final VAPT, then 2 weeks of remediation and retest. It assumes 3 engineers and a half-time designer. The 14 weeks are an estimate, to be replaced by the named team's person-loaded schedule (G0 condition 5). Critical items are marked \*.

| Package | Wks | Depends on | Effort | Owner | Risk |
|---|---|---|---|---|---|
| \*Identity, consents, device binding, recovery | 1–4 | G-L3 texts | M | code | Recovery edge cases |
| \*Nomination, destination binding, payday nudge, UPI hand-off | 2–5 | 0.4 | M | code | App variance |
| \*Evidence capture, review console, global dedupe, retention jobs | 3–7 | G-V | L | code | Review usability |
| \*Ledger: high-water engine, award rules, current-state model, reconciliation (§2a–2b) | 4–8 | G-R, G-L2 | L | code | Ledger errors |
| \*Randomisation service with concealed allocation | 5–7 | G-S | S | code | Low |
| \*Match and status files; portal with two roles and MFA | 6–9 | Ledger | M | code | Scope |
| Lessons and scripts; counsel copy review | 1–10 | G-L1 | M | process, vendor | Review delay |
| Monthly payday streak and progress screens | 7–9 | Ledger | S | code | Low |
| Hosting, KMS, backups, restore test | 1–3, 10 | — | S | infra | Low |
| \*Code freeze, then final VAPT | 11–12 | Build | M | vendor | Late findings |
| \*Remediation and retest; no new features | 13–14 | VAPT | M | code, vendor | A redesign needs a second retest |
| \*Store submission of the retested release candidate; incident tabletop | 14–15 | Retest | S | process, vendor | Store review delay |
| \*Payroll dry run per employer using fake data | 12–14 | Files | S | process, vendor | Cut-off mismatch |
| \*Final ethics approval and public pre-registration | 12–15 | Final materials | S | vendor | Committee changes the design |

If a VAPT fix needs a redesign of authentication, recovery or the ledger, a second retest is scheduled before submission. Enrolment waits for it.

The goal photo, OCR, the unsponsored cohort and the free app for ineligible invitees are all out.

**Phase 1 exit.** All of the following are done:
- the §3 flows pass acceptance testing with fake data;
- no high or critical VAPT finding is open after retest;
- counsel has signed off all copy;
- each employer has dry-run its P-Bank file and status cycle;
- ethics approval is granted and the pre-registration is public;
- the stores have approved the app;
- support, recovery and incident runbooks have been rehearsed.

### Phase 2: pilot run (about 18 weeks)

| # | Step | Why | Risk | Effort | Owner |
|---|---|---|---|---|---|
| 2.1 | 14-day enrolment window (§2f), with a generic HR invite to eligible staff. Randomise after baseline evidence is accepted | Builds the cohort | Low enrolment: activate the reserve employer | M | process, vendor |
| 2.2 | Run three cycles (§2a, §2b) | This is the pilot | Missed payroll cut-off | L | process, vendor |
| 2.3 | Safety and operations review after cycle 1, with no look at efficacy | Applies the stopping rules | Low | S | process |
| 2.4 | Support, recovery and disputes | Trust | Volume | M | process |
| 2.5 | Measure cost to serve: review minutes, tickets, employer admin hours | Economics | — | S | process |
| 2.6 | Cycle-3 measurement, registered analysis, reports | Evidence | Evidence non-submission | M | process |
| 2.7 | Arm A participation payments in the first P-Bank run after T_3 (§2f) | Keeps the promise to arm A | Paid from secured funds | S | process, vendor |
| 2.8 | Renewal proposals at the post-pilot price | Revenue | Rejection | M | process |

**Phase 2 exit.** The following are all done:
- data is locked;
- the registered analysis is complete and reports are delivered;
- participation payments are made;
- renewal decisions are recorded with their contract values;
- gross margin is computed from measured cost to serve.

### Phase 3: decide

The decision rule is in §2f. Its outcomes are mutually exclusive.

| Outcome | Decision |
|---|---|
| **Go**: the efficacy rule is "Go" (§2f); at least 2 of 3 employers sign renewals or expansions at or above the minimum ACV (§2e); measured gross margin is at least 60% at the renewal price, counting only automation already built; no stop event is unresolved | Raise the next round; run the post-results sales cycle (§2e); automate review triage and match files |
| **Inconclusive**: the efficacy rule is "Inconclusive", and at least 2 renewals are at the minimum ACV | One extension only. A second registered cohort runs at the renewing employers under the same rule, with the sample size fixed in advance by the statistician. No efficacy claims are made meanwhile. If it is still inconclusive, treat the effect as not shown: sell the operational product without efficacy claims or stop, and the founders decide |
| **Effect ruled out**; or fewer than 2 renewals at the minimum ACV; or G0 failed | Stop the match model. Test the paid consumer tier (ES §8) only if retention supports it; otherwise stop |

**Timing.** The post-results sales cycle is modelled in full (§2e): up to 6 months to signature plus up to 8 weeks of security review. Pitching during the pilot is upside, not a planning assumption. Ten paying employers is a financing milestone, not break-even (§2e).

## 2. Required planning outputs

### 2a. Money flow, routes and payment states

**Parties:**
- the employee, with their banks and UPI app;
- us, the app operator, who never holds money;
- employer HR, as programme owner;
- employer payroll and finance, as approver and payer;
- an authorised payout provider, under P-Provider only.

**Flow.**
1. The plan rules are versioned in the order form.
2. The employee enrols: work email, employee ID, separate consents and the experience self-attestation.
3. The employee nominates a savings account in their own name that is not the salary account. It is checked by name match (§2d).
4. The employee submits baseline evidence, then is randomised.
5. On payday, the employee moves money in their own UPI app.
6. After each cutoff, the employee submits evidence and the award is computed (§2b).
7. Payroll approves the file and the employer pays.
8. Payroll sends status back, and we reconcile and report in aggregate.

Employer money never enters our accounts, and we never see a PIN or OTP. G-L1 must confirm whether any route needs RBI authorisation **[assumption — verify]**.

**Routes.**
- **P-Bank (efficacy default; was A2).** The employer pays by bulk bank transfer into the nominated account, with a fixed narration made of the programme code and the cycle. That makes employer credits identifiable on the statement, so they can be excluded. The cost is that employer finance holds the participant's account number and IFSC from beneficiary set-up onwards (§2d).
- **P-Slip (operational pilots only; was A1).** The award is a gross payslip line inside net salary. Once moved into the fund, it can't be told apart from the employee's own money, so P-Slip pilots support operational learning only: no efficacy claim and no "employee-funded" claim. Their awards use the §2b rule computed on total fund growth.
- **P-Provider (out of the MVP; was B).** An authorised provider pays from an account the employer owns and prefunds **[assumption — verify]**.

**One route for efficacy.** Every employer counted towards the efficacy sample uses P-Bank. If G-R fails for P-Bank, the efficacy study cannot run as designed. The founders then choose between:
- operational pilots on P-Slip, priced as such, with no efficacy claims;
- a redesign whose outcome measures total balance growth, registered separately;
- stopping.

**Event timing.** P_k is payday and C_k is the payroll input cut-off, both fixed per employer at onboarding.

| Event | When |
|---|---|
| Cutoff T_k (balance snapshot) | P_k + 7 days |
| Evidence due | T_k + 5. Late evidence is accepted until T_{k+1}; its award is paid a cycle later and flagged |
| Review and award | By T_k + 10 |
| File approved | Before C_{k+1}; otherwise it rolls to the next run |
| Paid | P_{k+1}, or P_{k+2} if rolled. The award stays dated to cycle k |
| Status and reconciliation | P_{k+1} + 3 business days |

**Current-state model.** Every award line (match, starter or participation payment) is in exactly one state at a time. Ledger entries are append-only and signed. A correction never edits a line. It posts a negative entry against the original and a new positive line that references it.

| Group | State | Meaning |
|---|---|---|
| Outstanding | `computed` | Calculated; not yet fixed |
| Outstanding | `held` | Reason code: evidence flag, leaver check or account-change hold |
| Outstanding | `awarded` | Gross amount and rule version fixed |
| Outstanding | `in_file` | In a payroll file, with file ID and hash |
| Outstanding | `approved` | Approved by payroll |
| Outstanding | `payslip_recorded` | Gross line recorded on the payslip for TDS (per G-L2) |
| Outstanding | `transfer_initiated` | Batch and line reference issued |
| Outstanding | `pending` | Bank has not confirmed |
| Outstanding | `failed_retry_due` | Failed or returned; one retry is due in the next run |
| Outstanding | `alt_account_required` | Second failure. The participant is asked to verify an alternate account in their own name (§2b); the amount stays owed |
| Terminal | `credited` | Bank confirms the credit |
| Terminal | `paid_in_final_settlement` | The leaver was paid through final settlement |
| Terminal | `rejected` | Payroll rejected it before payment, with a reason. Followed by a corrected line, or by escalation under the contract |
| Terminal | `superseded` | Replaced by a corrected line; its negative entry is posted |
| Terminal | `lapsed` | Only if G-L2 explicitly permits it for that award type, and only after the alternate-account and final-settlement routes are exhausted |
| Terminal | `recovered` | An overpayment was recovered as G-L2 allows |

**Exits from terminal states.** Terminal means no further *planned* step. Two bank-driven events can still move a line, and each is logged with the bank reference:
- a bank return after credit: `credited` → `failed_retry_due`;
- an overpayment recovered under G-L2: `credited` → `recovered`.
No other terminal state ever changes. Corrections use superseding lines instead (amended 2026-12-21 after the product-docs review).

**Reconciliation invariants (P-Bank).**
- **Per line:** the signed sum of a line's entries equals its current amount, and a superseded line's current amount is zero. So a voided original and its replacement are never double-counted.
- **Per file:** the file total equals the sum of current amounts across all lines in the file, grouped by state as (`credited` + `paid_in_final_settlement` + `recovered`) + (`in_file` + `approved` + `payslip_recorded` + `transfer_initiated` + `pending` + `failed_retry_due` + `alt_account_required`) + `rejected` + `lapsed`.
- **Per participant:** the total awarded equals the total paid plus outstanding plus lapsed.
- Any gap blocks the next file.

P-Slip has its own row set (`in_run` → `run_finalised` → `settled_in_net_pay`) and the same invariants. P-Provider adds `requested`, `accepted`, `processing` and `reversed`, driven by webhooks with an idempotency key of file ID plus line ID.

**What the app shows.** The gross amount, "₹X from your employer, before tax". An expected net figure appears only when payroll supplies an authoritative calculation. Otherwise the app shows the gross amount with the line "Tax is deducted as your payroll applies it".

**Edge cases:**
- **Duplicates:** at most one line per employee, cycle and award type.
- **Leavers:**
  - earned awards and any participation payment due are paid in final settlement;
  - no new awards for cycles that close after the last working day;
  - the account continues free (ES §7), and the employer link is removed 90 days later.
- **Disputes:** answered in-app within 5 business days. We own calculation, payroll owns payment execution, and the banks own UPI failures.

### 2b. Verification and reward basis

**What is rewarded: growth above a high-water mark.** The definitions:
- **Credits_t:** cumulative employer credits identified on statements since the baseline, net of any reversals. For P-Bank, these are the actual amounts credited with the programme narration, whatever the gross award was. Transfers in from a former nominated account also count here (see account change).
- **AB_t (adjusted balance):** the balance at time t minus Credits_t.
- **H_0:** AB at the baseline.

For each cycle k:
- G_k = AB at T_k − H_{k−1}
- Match_k = min(cap, 50% × max(0, G_k))
- H_k = max(H_{k−1}, AB at T_k)

The high-water mark only rises. Money that was withdrawn and put back can never earn twice. Withdrawals are never questioned, never reverse an earned award, and never lower H. Growth above the cap in one cycle is not carried forward to later cycles, which keeps the employer's cost predictable. Carry-forward is an option the founders can add later.

**Worked examples** (arm B; cap ₹500 a cycle; baseline AB = ₹0, so H_0 = ₹0):

| Case | T_1 | T_2 | T_3 | Matches |
|---|---|---|---|---|
| Steady saver | AB ₹1,000 | AB ₹2,000 | AB ₹3,000 | ₹500, ₹500, ₹500 |
| Lump sum | AB ₹5,000 | ₹5,000 | ₹5,000 | ₹500, then 0, then 0 (no carry-forward) |
| Withdraw and rebuild (R2 #5) | Deposits ₹500: AB ₹500, H ₹500 | Withdraws ₹500: AB ₹0, H stays ₹500 | Redeposits ₹500: AB ₹500, so G = 0 | ₹250, 0, 0. v2's formula paid ₹250 again at T_3 |
| Late evidence | No statement for T_1 | A statement covering T_1 and T_2 arrives before T_2's deadline | — | Cycle 1 is computed from the T_1 balance on that statement and paid a cycle late. If T_1 can't be read, cycle 1 earns nothing and growth is measured at T_2 against H_0 |
| Employer-credit reversal | Match ₹250 credited, then returned by the bank | — | — | Credits_t falls by ₹250 when the return posts, so AB is unchanged. The line moves to `failed_retry_due` |
| Tax withholding | Gross award ₹500; TDS taken through salary; ₹500 credited by P-Bank | — | — | The ₹500 credit is excluded. If payroll nets the TDS off the transfer instead (say ₹450 credited), ₹450 is excluded. Either way the exclusion uses the actual credit |
| Account change | At T_1, old account AB ₹2,000, H ₹2,000 | Change verified mid-cycle: the old account's final AB is frozen at ₹2,000. The new account's baseline balance B_new is ₹300 | New account balance ₹1,800, including ₹1,000 moved from the old account | AB = 2,000 (frozen) + (1,800 − 300 − 1,000 transferred in) = ₹2,500; G = ₹500 → match ₹250 |

The account-change rule needs the old account's statement up to the change date, and the transfer from the old account must be identifiable on the new statement. If either is missing, the new account starts fresh: H_new equals AB_new at verification, and the frozen balance is dropped from later cycles.

**Primary outcome is separate.** The research outcome (§2f) is AB at T_3 minus AB at baseline, at least ₹1,500. It is a balance measure and doesn't use H, so the payment rule can't distort it. The two can differ in withdraw-and-rebuild cases, and the analysis reports how often they do.

**Binding the destination.** Where the user's UPI app supports paying to an account number and IFSC **[assumption — verify]**, the UPI destination is built from the verified account details. A VPA the user enters is accepted only if the G-V harness shows a binding method that proves *payments to the VPA* land in the nominated account. One candidate: the participant pays a random small amount *to* the VPA from another account, and that exact credit appears on the nominated account's bank-generated statement. A test credit *from* the VPA doesn't prove this (R2 #9). Changing the account or the VPA restarts verification and starts a 7-day hold.

**Evidence standard.** A bank-generated statement, preferably a downloaded PDF. It must show:
- a masked account number matching the nominated account;
- the holder's name;
- a date range covering the cutoff;
- the closing balance and the transactions.

Single-line crops are rejected. At T_3 we request one statement running from baseline to T_3 and cross-check it against the earlier submissions.

**Controls:**
- **Global duplicate detection** across all users and employers, using file hashes, image fingerprints and keyed hashes of transaction references. One participant per account, enforced by a keyed hash of account number and IFSC.
- **Blinding:** reviewers don't see arm labels. Under P-Bank the employer credits reveal the arm anyway, so blinding is partial, and the report will say so.
- **Validation:** a second reviewer checks flagged items. Seeded submissions with known ground truth enter the queue monthly in Phase 2.
- **Retention:** images are kept until 90 days after the cycle's payment or until the research data lock, whichever is later, then deleted. Extracted values and keyed hashes stay with the ledger.
- **Third-party data:** counterparty names in statements are not extracted, and the viewer masks them where the format allows (§2d).

**G-V adversarial test.** Run only under the approved tester protocol (§2d).
- **Coverage:** the bank, UPI app and OS combinations behind at least 80% of nominated accounts in the discovery interviews.
- **Attacks:**
  - edited amounts, balances and dates in images and PDFs;
  - statements built from templates;
  - replays, by the same user and by different users;
  - an account other than the nominated one, including accounts with the same last four digits;
  - circular transfers within a cycle and across cycles, including the withdraw-and-rebuild case;
  - two users sharing one account;
  - a VPA that doesn't route to the nominated account.
- **Effort assumed:** free editing tools and up to 30 minutes per forgery.
- **Volume:** at least 100 forged and 100 genuine submissions, all reviewed blind.
- **Pass:**
  - at most 1 forgery accepted, which puts the one-sided 95% upper bound at about 5%;
  - genuine rejections at most 10%;
  - the high-water engine reproduces the expected awards on every scripted case above;
  - destination binding has no false pass.
- Review minutes are measured for §2e.

**Automation path (costed in §2e):**
1. Parse bank-generated PDFs.
2. Check digital signatures where banks provide them **[assumption — verify]**.
3. Later, use Account Aggregator data through a regulated partner (ES §6).

### 2c. Opinion gates: acceptance criteria

Each opinion must be written, dated and route-specific. Before G-P, each one must be turned into the requirements below.

| Gate | The opinion must settle | Contract | Product | Payroll |
|---|---|---|---|---|
| G-L1 Regulatory | Whether emergency-fund coaching that touches no securities falls outside SEBI's adviser rules **[assumption — verify]**; every amber item in the matrix below; the RBI position on UPI hand-off, account checks, payouts and the participant-funding mechanism; no issue under gaming law (S5), lottery, prize-chit or deposit laws; nudges against the 2023 dark-patterns guidelines; permitted marketing claims | No-advice warranty; schedule of permitted claims; funding-mechanism clause | Locked copy library | — |
| G-L2 Tax and employment | For each route: the tax character and TDS of match, starter and participation payments under the law in force for the pilot year **[assumption — verify]**; whether they count as wages for PF, gratuity or bonus, and the on-cost rate; whether an earned award is owed compensation, and so whether it may ever lapse; alternate-account and final-settlement treatment; whether tenure-based eligibility, randomisation and arm-specific payments are lawful; conditionality on saving; overpayment recovery; record keeping; GST on our fee and TDS on our invoices | On-cost inside the budget; gross promise; clauses for leavers, corrections, recovery and unpayable awards | Gross amount; expected net only from payroll | State-machine fields; narration; timing |
| G-L3 Privacy | The applicable framework: the DPDP Act and Rules as in force, and the IT Act and SPDI Rules to the extent they still apply **[assumption — verify]**; the basis for processing employee data, including consent given in an employment setting; the role table below; third-party data in statements; consent and notice texts; the retention schedule (§2d); vendors processing outside India; research data and pseudonymous records treated as personal data; incident duties and timelines **[assumption — verify]**; 18+ gating; the tester protocol (by W4) | DPA roles for each purpose; incident information-sharing; payroll-file and beneficiary-record deletion | Consent screens; deletion jobs; masking | Minimal file contents; beneficiary deactivation |

**SEBI coaching matrix (draft for G-L1).** In the MVP, no free text reaches any model (ES §8).

| Use case | Green | Amber | Red |
|---|---|---|---|
| Fund target | Arithmetic on costs the user picks; "guides often suggest 3–6 months" | A target based on the user's situation | Any product link |
| Payday amount | The user's own amount, half of it, or skip | An amount the app proposes from salary | Splitting money across products |
| Where to keep it | "A savings account in your name you can use any time" | A neutral explainer of account categories | Naming a bank, fund or scheme |
| Lessons | Factual, reviewed and dated | Explaining the tax regimes | Tax-saving product picks or insurance |
| Off-script questions | "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees" | Human support applying this matrix | Free-form AI or risk profiling |

**Role hypothesis for G-L3.** Counsel decides. DPDP may allow joint fiduciaries **[assumption — verify]**.

| Purpose | Our likely role |
|---|---|
| Account, coaching, reminders, support, security | Fiduciary |
| Eligibility and match calculation (the employer sets the rules, we set the means) | Fiduciary or joint fiduciary |
| Match file, beneficiary set-up and payment | We disclose with consent; the employer is fiduciary for payroll and its bank records |
| Aggregate reports | Fiduciary, producing suppressed totals |
| Research | Fiduciary, possibly jointly with the reviewing institution |
| G-V tester panel | Fiduciary, under the tester protocol |

### 2d. Pre-build procurement pack (draft v0.2)

These pack items are not drafted here: company file, MSA, order form, DPA, sub-processor list, SLA, policies, questionnaire answers, insurance and a certification roadmap (v1 §2c).

**Interim tester-panel protocol (needed before any real statement is collected; approved by privacy counsel by W4).**
- **Who:** adult volunteers, not employees of any prospect. Each signs a written consent naming the purpose (the G-V test and the UPI harness only).
- **Notice:** what is collected, who sees it, how long it is kept, and how to withdraw.
- **Redaction:** testers may redact counterparty names before upload. Our viewer masks counterparties where the format allows.
- **Handling:** a separate storage bucket in India, a no-download viewer, two named reviewers, and access logs.
- **Retention:** raw statements are deleted within 30 days of the G-V report. Only the aggregate results and the forgery corpus are kept, with genuine statements excluded from the corpus.
- **Withdrawal:** deletion within 7 days of a request.

**Data-flow map.** Each vendor's processing location must be confirmed from its DPA during Phase 0. Where the table says "India", that is a requirement, not a finding.

| Flow | Data | Destination and location | Protection | Retention |
|---|---|---|---|---|
| App to API | Account data | Our backend, India | TLS, device binding, field encryption | Life of the account; erased within 30 days of deletion |
| Login codes | Phone number and code | SMS gateway, India (DLT registration **[assumption — verify]**) | Code only | Vendor minimum |
| Push | Device token and generic text, with no amounts or names | Google and Apple push services, outside India **[assumption — verify]** | Pseudonymous tokens | Set by the vendor |
| Email | Address and text without amounts | Email vendor, India preferred | DPA | Vendor minimum |
| Crash reports | Device details, scrubbed traces | Vendor, or self-hosted if the vendor is outside India | PII scrubbing | 90 days |
| Support | In-app ticket text | Helpdesk, India preferred | No evidence images | 1 year after closure |
| Name match | Account holder name compared with the profile name | In-house comparison on the statement name. If a penny-drop or verification vendor is used, it gets account number, IFSC and name, under a DPA | Minimum fields; no vendor until G-L3 approves it **[assumption — verify]** | Result only; the vendor deletes the rest per its DPA |
| Evidence | Statements, which include counterparties (third-party data) | Our object store, India | Per-object encryption; no-download viewer; watermarks; counterparty masking where possible; counterparties never extracted | §2b window |
| Tester data | G-V statements and harness logs | Separate bucket, India | Tester protocol | 30 days after the G-V report |
| P-Bank beneficiary set-up | Name, account number, IFSC, employee ID | Employer finance and its bank portal, once per participant | One-time link, never email; employer adds the beneficiary and confirms | Employer deactivates the beneficiary within 30 days of programme exit or an account change, and confirms. Bank-side records are kept as banking law requires, which is outside our control **[assumption — verify]** |
| Account change | New account details; deactivation of the old | Same as set-up | 7-day hold; old-device and email notice | As above |
| Payroll file | Employee ID, name, cycle, award type, gross amount, beneficiary reference | Employer payroll | File controls below | Employer deletes it, per the DPA |
| Recovery form | Fresh statement showing the holder name | Our object store, India | Same as evidence | Deleted 30 days after recovery closes |
| Transaction-reference hashes | Keyed hashes for dedupe | Ledger, India | Key held in KMS | With the ledger |
| Reports | Totals, minimum cell size 25 | Programme owner | Suppression enforced in code | Per contract |
| Research data | Pseudonymised data; the linking key is held by a data steward | Separate store, India | No row-level download | The approved period |
| Audit logs | Pseudonymous IDs, employer ID, timestamps | Write-once storage, India | Separate keys | At least 1 year |
| Backups | Everything above that lives in our stores | India | Separate keys | 35 days |

SMS, push and email vendors learn that a person uses the app, and when. To limit this, SMS is used only for login codes and reminder text stays generic.

**Pseudonymous records are personal data.** Audit logs, research data and backups are treated as personal data unless G-L3 concludes that what remains cannot reasonably be linked to a person. Employer IDs, timestamps and payroll records could make relinking possible. v2's claim that deleting the lookup leaves logs "unlinked" is withdrawn.

**Payroll files:**
- The portal generates a file on demand. The link lasts 48 hours, works once per approver and is watermarked. Files are never sent by email.
- Under P-Bank, account details go to the employer once, at beneficiary set-up. Monthly files carry beneficiary references, not account numbers.
- We parse uploaded status files and then delete them.
- The employer deletes downloaded files when the run closes, except records the law requires. The approver confirms this when approving the next file.

**Threat model.**

| Threat | Scenario | Controls | Test |
|---|---|---|---|
| Account takeover | SIM swap, then changing the nominated account to divert P-Bank payouts | Device binding. An account change needs name-matched re-verification, a 7-day hold, and notice to the old device and email | Recovery drill; VAPT |
| Forged or replayed evidence | Edited or shared statements | §2b controls; monthly cap | G-V; seeded items |
| Recycled savings | Withdraw and redeposit to earn again | High-water rule | G-V scripted cases |
| Wrong VPA | Payments to a VPA that doesn't reach the nominated account | Binding test (§2b) | G-V |
| Shared accounts | Two participants nominate one account | One participant per account hash | G-V |
| Insider misuse | A reviewer copies statements | Two named reviewers; no-download viewer; access logs reviewed weekly | Log audit |
| Employer over-reach | A manager asks for individual data | Contract; portal roles; suppression in code; access report to the employer | Tabletop |
| Beneficiary-record leak | Account details persist in a treasury portal | Deactivation duty and confirmation; DPA audit right | Contract audit |
| Payroll file leak | A CSV left on a shared drive | File controls above | Contract audit right |
| Support impersonation | A scammer poses as us | Support only in the app. We never call and never ask for an OTP, PIN or password | Copy review |
| Vendor incident | Push service, helpdesk or verification vendor breached | Minimal content; DPAs | Vendor review |
| Re-identification | Research data or logs linked back to people | Key separation; no free text; small-cell suppression; treated as personal data | Ethics review |

**Recovery design.**
- **Lost device, same number:** the user logs in on the new device with a login code. The app is read-only for 72 hours, and the account and VPA can't change for 7 days. The old device and the registered email are told.
- **New number:** the user requests the change from the old device if they still have it. Otherwise they use a web form, verified by a code to the registered email and a fresh statement showing the holder name. The old number is told.
- Payouts keep going to the account already verified.
- Trained ops staff handle recovery from a scripted checklist, never by phone, and every step is logged.

**Incident plan outline.**
- **Severity levels:** 1 is exposure of financial data or wrong payouts. 2 is a breach of the privacy wall or a vendor incident. 3 is availability.
- **Roles:** the technical founder leads the incident; the commercial founder runs communications. The grievance officer, counsel on call and the employer contacts named in each DPA are also involved.
- **Response:** triage within 1 hour, then contain and assess.
- **Notifications:**
  - CERT-In within its window for reportable incidents, believed to be 6 hours **[assumption — verify]**;
  - the Data Protection Board and affected users as the DPDP Rules require **[assumption — verify]**;
  - employers as each DPA requires.
- A severity-1 incident pauses matches.
- Run a tabletop exercise before pilot 1 and after major changes. Hold a post-incident review within 10 business days.

**Audit-log specification.**
- **Logged events:**
  - staff and employer logins, and role changes;
  - evidence viewed, accepted or rejected;
  - award computations and state changes;
  - file generation, download, approval and upload;
  - report views and exports;
  - consent changes, and account or VPA changes;
  - deletion requests and completions;
  - rule-version changes and allocation reveals.
- **Fields:** event ID, UTC time, the actor's pseudonymous ID and role, action, object type and pseudonymous ID, employer ID, result, request ID, and the hash of the previous event.
- **No direct identifiers** in the log. Erasure deletes the link in the main database. The remaining entries are still treated as personal data (above) and kept only for the stated period.
- **Storage:** write-once storage in India, kept for at least 1 year. The CERT-In minimum is 180 days **[assumption — verify]**.
- Each employer gets a monthly report of its own access.

**Backup erasure.** Deleted records leave the backups when those backups expire after 35 days. Any restore replays the deletion log before the system goes live.

### 2e. Economic model and monthly cash model

The match, starter, participation payments and on-cost are the employer's money. They never pass through our accounts or appear in our revenue.

**Participant-funding mechanism (G0 condition 2).** Before enrolment, every employer obligation to participants must be secured by a mechanism G-L1 and G-L2 approve, without the money passing through the company. Obligations include match, starter, participation payments, tax and on-cost. Options, in order of preference:
1. **Prepayment to an authorised third party**, such as an escrow or trustee, released against approved files **[assumption — verify]**.
2. **A ring-fenced budget the employer controls:** a dedicated cost centre approved by the CFO, plus an irrevocable written undertaking in the order form to pay all earned and participation amounts. Backed by a contractual remedy, and where counsel advises, a bank guarantee.
3. **Another mechanism** counsel approves.

The company never pays participant amounts from its own funds. If an employer defaults, we escalate under the contract and tell affected participants plainly what is owed and by whom. Earned amounts for leavers are paid in final settlement (§2a).

**Steady-state employer (after the pilot, no randomisation; all figures assumed).**

| Item | Value |
|---|---|
| Enrolled staff, N | 250 |
| Price | Minimum ACV ₹15 lakh, covering up to 250 enrolled; ₹200 a month for each extra enrolled employee |
| Revenue a month | ₹1.25 lakh; ₹1.1875 lakh after 5% non-payment |
| Direct cost a month | ₹45,000 manual (₹100 per participant + ₹20,000 of employer service) or ₹30,000 automated (₹40 per participant) |
| Contribution per employer | ₹73,750 manual or ₹88,750 automated a month |
| Churn and replacement | 20% of employers lost each year. Replacing them costs ₹1.5 lakh of acquisition per new logo (travel, pilots, pre-sales). At steady state that's about ₹2,500 per employer per month |
| Contribution net of replacement | ₹71,250 manual or ₹86,250 automated a month |
| Employer's total yearly cost | ₹15 lakh ACV + an expected ₹4.5 lakh of match + on-cost (0–15% of the match, a placeholder until G-L2) ≈ ₹19.5–20.2 lakh |
| Cash timing | Billed quarterly in advance on 30-day terms, with GST on top. TDS deducted from our invoices comes back through tax filings **[assumption — verify]** |

**Fixed-cost ramp, F(n), ₹ lakh a month, by number of paying employers n:**
- **Base, n ≤ 10: ₹15 lakh.** This covers 2 founders, 3 engineers, half a designer, 1 ops person, 1 salesperson, tools, compliance and infra.
- **Implementation and support:** +₹1.5 lakh for each block of 8 employers above 10.
- **Engineering:** +₹2.5 lakh for each block of 15 employers above 10.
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

**Break-even.** Because hires come in steps, contribution can cross F(n) and then fall back below it at the next hire (R2 #8). The plan therefore uses the *durable* break-even: the employer count above which contribution never falls below F again.
- Manual review: first crossing at 38 employers, durable at 44.
- Automated review: first crossing at 25, durable at 30.

The practical target is to have review automated before about 25 employers, giving a durable break-even of about 30.

**ACV sensitivity (durable break-even, manual / automated):**

| ACV | Manual | Automated |
|---|---|---|
| ₹12 lakh | Not reached by 120 employers | 57 |
| ₹15 lakh | 44 | 30 |
| ₹18 lakh | 23 | 20 |
| ₹20 lakh | 20 | 16 |

**₹15 lakh stays as the minimum ACV, but on a changed premise.** v2 said break-even was 29–34 employers. With the ramp it is 30 to 44, depending on automation. Raising the floor to ₹18 lakh would bring break-even down to about 20–23, but G-P will show whether buyers accept ₹15 lakh at all. §6 asks the founder to reconfirm the floor.

**Pilot economics.**
- **Fee:** the hypothesis is ₹2 lakh per employer, tested at ₹1.5–3 lakh.
- **Direct cost per pilot:** ₹1.5–2.4 lakh.
- **Explicit subsidy across 3 pilots:** ₹1.2 lakh at a ₹2 lakh fee, or ₹2.7 lakh at ₹1.5 lakh, before build and compliance costs. Pilots buy evidence, not runway.
- **Employer budget ceiling** at 250 enrolled at 2:2:1:
  - arm A: 100 × ₹1,000 participation payment = ₹1.0 lakh;
  - arm B: 100 × ₹1,500 maximum match = ₹1.5 lakh;
  - arm C: 50 × ₹2,000 = ₹1.0 lakh.
  - **Total:** ₹3.5 lakh plus on-cost, all secured under the mechanism above.

**Monthly cash model, post-G0 (base case, ₹ lakh).**

| Months after G0 | Stage | Team (FTE) | Burn a month | Stage total | Cumulative |
|---|---|---|---|---|---|
| 1 | Staffing | Conditional hires start | 8 | 8 | 8 |
| 2–5 | Phase 1, 14 weeks plus slack | Adds 3 engineers, content and QA 0.5; VAPT and retest | 12 | 48 | 56 |
| 6–10 | Phase 2, about 18 weeks | Founders, 2 engineers, 1 ops, researcher 0.25 | 10 | 50 | 106 |
| 6–10 | Pilot direct operations (all 3 pilots) | Review and support beyond the team | — | 7.2 | 113.2 |
| 11–18 | A full post-results sales and security cycle (up to 6 months plus 8 weeks) | Adds 1 salesperson | 13 | 104 | 217.2 |
| — | Contingency, 20% | | | 43.4 | 260.6 |

**G0 cash test.** At least **₹2.61 crore** of unrestricted cash at G0. Phase 0 spend comes on top: ₹28–45 lakh, funded to the ₹45 lakh delayed case. That makes about **₹3.06 crore** in total.

Pilot fees (₹4.5–9 lakh) and renewals are excluded from the test. Each renewal at the minimum ACV would add ₹3.75 lakh a quarter from about month 11.

Refresh this table monthly with actuals.

### 2f. Pre-registered pilot design

**Eligibility:**
- current-employer tenure of 3 years or less (HR-verified);
- self-attested total full-time experience of 3 years or less (ES §8);
- age 18+;
- a savings account in the participant's own name that is not the salary account;
- consent, and accepted baseline evidence.

Employers give aggregate eligible headcount by pay band. Invitees who don't qualify get a polite decline and can join a waiting list for a later consumer launch. They don't get a free app in the MVP.

**Arms.** Individual randomisation at A:B:C = 2:2:1, stratified by employer and by 4 self-reported take-home pay bands.
- **A:** the app and payday reminders, plus a **fixed participation payment of ₹1,000**. It is paid in the first P-Bank run after T_3, whatever the participant saved, provided they haven't withdrawn from the research. Leavers receive it in final settlement.
- **B:** the app and reminders, plus a 50% match on growth above the high-water mark (§2b), capped at ₹500 a cycle. This is the default commercial package.
- **C:** B, plus a ₹500 starter in the first payroll after enrolment.

**Why a fixed payment.** v2's waitlist matched arm A's saving *after* T_3, which gave arm A a reason to hold off saving during the trial (R2 #2). A fixed amount, named in the consent and the registration, removes that reason. An expected unconditional payment can still have a small income effect, so the amount and timing are fixed before registration and not changed afterwards.

The statistician and the ethics reviewer will decide whether every arm gets the same participation payment. The trade-off:
- **Paying all arms** keeps everything except the match equal across arms, but adds about ₹1.5 lakh per employer to the budget.
- **Paying arm A only** is cheaper and still removes the delay incentive, but it gives arm A a small cash difference the other arms don't get.

The default is arm A only.

**Allocation.** The independent statistician generates permuted blocks of 5 and 10 within each stratum before enrolment. The app reveals an assignment only after baseline evidence is accepted, and every reveal is logged.

**Windows.**
- Enrolment runs for 14 days starting the day after a payday, so every participant sees exactly three paydays.
- The baseline is the balance on bank-generated evidence captured during onboarding.
- Cutoffs T_1, T_2 and T_3 follow §2a. T_3 falls about 83–96 days after enrolment.
- T_3 evidence is accepted until T_3 + 14. After that the outcome counts as missing.

**Primary outcome.** AB at T_3 minus AB at baseline is at least ₹1,500. AB excludes identified employer credits (§2b). The threshold is to be confirmed from discovery data before registration.

**Controlling estimand and analysis:**
- **Contrast:** B against A.
- **Estimand:** the intention-to-treat risk difference. Missing T_3 evidence counts as not achieved.
- **Estimator:** a linear probability model with arm and stratum fixed effects, HC2 robust errors and a 95% CI.
- **Sensitivity:** multiple imputation; Lee bounds for the effect among people who submit evidence.

**Decision rule (registered; the statistician to confirm).** Mutually exclusive:
- **Go:** the lower 95% CI bound for B − A is above 0, **and** the point estimate is at least 7 ITT points.
- **Effect ruled out:** the upper 95% CI bound is below 7 ITT points.
- **Inconclusive:** anything else.

Any result that is Go has an upper bound above 7, so it can't also be ruled out.

At the planned sample, the point-estimate condition doesn't bind. Clearing zero already needs an estimate above about 9.5–10 points (1.96 × SE, with SE about 4.8–5.1 points). The condition starts to matter only above about 257 per arm. It is there so that a larger extension cohort can't turn a commercially small effect into a "Go".

**Differential submission.** If B and A evidence-submission rates differ by more than 10 points, "Go" also requires the Lee lower bound for the effect among people who submit evidence to be above 0. This assumes that being matched doesn't make anyone *less* likely to submit (monotonicity), which the statistician must confirm. "Effect ruled out" is unchanged.

**Secondary outcomes (Holm-adjusted):**
- C against A on the primary outcome;
- any positive growth at T_1;
- the amount of AB growth at T_3, winsorised at the 99th percentile.

**Exploratory outcomes:**
- regressivity, through take-up, qualifying contributions and treatment effects by pay band;
- C against B;
- drawdown and rebuild events;
- how often the payment rule and the outcome measure diverge;
- estimates for each employer;
- survey items on borrowing in order to save and on feeling pressured.

**Power** (to be replaced at G-S by the statistician's simulation, using Phase 0 headcounts, conversion and employer-level variation).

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

**Sensitivity to conversion.** 1,930 invitations give 405 randomised at 21% conversion, 367 at 19% and 347 at 18%. The design therefore tolerates conversion down to about 18%. Below that, the reserve employer is activated.

**Invitation requirement (replaces the 560 quota):**
- **Total:** at least 1,930 invitations across the efficacy employers.
- **Per-employer minimum:** 400 invitations, backed by HR-verified tenure-eligible headcount.
- **Reserve:** a fourth P-Bank employer, signed or with a dated decision at G0, to be activated if randomised numbers fall short.

**What this implies for the ICP.** If about half of staff have 3 years' tenure or less **[assumption — verify]**, the 400 minimum needs roughly 800 staff, compared with v2's 1,100. The three employers together need about 3,860 staff. A mix of one large firm and two mid-sized ones works.

**If invitations fall short:**
- activate the reserve employer;
- turn the experience self-attestation into a subgroup flag instead of a filter;
- or accept lower power and disclose it.

The decision rule doesn't change.

**Stopping rules.** Pause enrolment or matches if any of these happen:
- any individual financial data is exposed;
- individual data is disclosed without authorisation, or employer staff outside authorised payroll roles get access to it (our authorised reviewers are not a trigger);
- 2 or more credible reports of pressure to enrol;
- more than 2% of award lines in a cycle are wrong;
- 10% or more of surveyed participants say they borrowed to save, which goes to ethics review.

The pilot never stops early because the match appears to be working.

**Ethics.**
- **Review:** an institutional ethics committee or IRB at a university or research institute that agrees in writing to review a commercially funded study. The pre-review happens before G0 (G-S). Final approval comes in Phase 1.
- **Registration:** on a public registry such as AEA or OSF before enrolment. Registration is not ethics approval.
- **Consent:** separate research consent explains randomisation, the participation payment, and that payroll can work out a participant's arm from the award lines.
- **Leaving:** participants who leave keep the awards they have earned and any participation payment due.
- **What employers see:** totals only, with a minimum cell size of 25. Pay-band results are pooled across employers.

**Generalisability.** Report the share of invitees excluded for lacking a second account. Requiring one is a research rule only.

### 2g. Sources appendix

Carried forward from v2 unchanged. The orchestrator verified these sources, accessed 2026-12-19.

| ID | Claim | Used in | Source | Published | Type | Confidence | Recheck trigger | Owner |
|---|---|---|---|---|---|---|---|---|
| S1 | Fi wound down banking on its platform; accounts moved to FedMobile | ES §1 | TechCrunch, https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform | 2026-03-11 | Press | Medium | Use in a pitch deck | Commercial founder |
| S2 | Fi pivoted to AI-led B2B | ES §1 | Inc42, https://inc42.com/buzz/cash-strapped-fi-money-pivots-to-ai-led-b2b-play/ | Not recorded | Press | Medium | Use in a pitch deck | Commercial founder |
| S3 | Jar FY25: about 35M users, revenue up about 9x, profitable Jan–Jun 2025 | ES §1 | Business Standard, https://www.business-standard.com/companies/news/jar-fy25-results-revenue-surges-profitability-gold-savings-125091900587_1.html | 2025-09-19 | Press | Medium | Next annual results | Commercial founder |
| S4 | Jar is profitable; daily UPI AutoPay is its core habit | ES §1, §3 | TechCrunch, https://techcrunch.com/2025/09/18/indian-fintech-jar-turns-profitable-by-helping-millions-save-in-gold/ | 2025-09-18 | Press | Medium | As S3 | Commercial founder |
| S5 | Online Gaming Act 2025 (assent 2025-08-22) bans online money games of chance or skill and payment processing for them | §2c G-L1 | PIB, https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/aug/doc2025821618101.pdf | Aug 2025 | Government | High on scope; counsel decides how it applies | Rules or amendments notified | Product founder, with counsel |
| S6 | WhatsApp Business API bars general-purpose AI assistants (new users from 2025-10-15, all users from 2026-01-15) | ES §1; §3 | TechCrunch, https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform | 2025-10-18 | Press | Medium | Before any WhatsApp use | Product founder |

**Unverified claims, with owner and recheck trigger.** Each must be checked before G-P unless the trigger says otherwise.

| Claim | Owner | Trigger |
|---|---|---|
| The SEBI adviser boundary; RBI position on UPI hand-off, account checks, payouts and escrow-style funding; the 2023 dark-patterns guidelines | Counsel | G-L1 |
| The income-tax law in force; TDS; Labour Codes status; on-costs; whether earned awards may lapse; MSME payment terms | CA firm and employment lawyer | G-L2 |
| DPDP Act and Rules dates, duties and breach timelines; continuing IT Act / SPDI rules; consent in employment; third-party data; joint fiduciaries; cross-border rules; CERT-In's 6-hour and 180-day figures | Privacy counsel | Tester protocol by W4; G-L3 |
| UPI intent limits; account+IFSC payments; iOS hand-off; VPA binding; PDF statement signatures; penny-drop availability | Technical founder | 0.4 and G-V |
| Bank-side retention of beneficiary records | Counsel and employer finance | 0.6 workshops |
| DLT registration; app-store finance policies; push services processing data outside India | Technical founder | 0.10 (before G0); vendor DPAs |
| Tenure mix in target firms; second-account ownership; conversion rates | Product founder | 0.2, 0.7 and HR headcounts |
| Account Aggregator data goes only to regulated entities | Counsel | Before any Account Aggregator work |
| Walnut, Money View, Mint, Cleo's FTC settlement, Digit | Commercial founder | Use in a pitch deck |
| SEED, Save More Tomorrow, Soman & Cheema, Kivetz et al., Dai, Milkman & Riis, Gneezy & Rustichini, H&R Block (a hypothesis only for India, ES §8) | Product founder and statistician | Before registration |
| Sales-cycle, churn, acquisition-cost and cost-to-serve assumptions; the fixed-cost ramp | Commercial founder | Phase 0 pitch log; Phase 2 measurements |

## 3. MVP spec

**Employee app:**
1. **Invite and sign-up:** an employer link and code; phone login with an auto-filled code; an 18+ check and a work-email check; the experience self-attestation; a layered notice; four separate consents (terms, sponsorship sharing, research, notifications). A "What your employer sees and never sees" screen comes before enrolment. Ineligible invitees get a polite decline and can join the consumer waiting list.
2. **Emergency Fund jar:** the user can rename it; there is no photo. Essential costs come from presets. Targets for 1 and 3 months are worked out on the device. The user picks their payday and plan amount from presets.
3. **Nominate an account:** a savings account in the user's own name that is not the salary account, checked by name match and bound as in §2b.
4. **Baseline statement check,** then randomisation, then the plan screen for the user's arm, then the first save as the last onboarding step (ES §1).
5. **Payday nudge:**
   - a local notification with no amount on the lock screen; the copy says "It's payday";
   - choices are [Move ₹X], [Half] and [Skip];
   - on Android the app opens the UPI app; on iOS it shows details to copy;
   - on return: [Done], [It failed] or [Later].
6. **Cycle statement check:** a guided statement upload, with metadata stripped. Arms B and C see the gross award and the pay date. They see an expected net only when payroll supplies it.
7. **Progress:**
   - fund growth and milestones at 1 and 3 months of costs;
   - a monthly payday streak with one flex month every six months and no loss alerts;
   - a withdrawal gets "This is what it's for". The app explains plainly that money put back after a withdrawal isn't matched again until the fund passes its previous high.
8. **Lessons and coach:** 8–12 reviewed 2-minute lessons in English and Hinglish. The coach is scripted flows with fixed buttons, sends at most 3 nudges a week and respects quiet hours.
9. **Settings:** notifications, language, consent withdrawal, data download, deletion, support and recovery. A permanent note says we never ask for an OTP, PIN or password. The account continues free after the user leaves the employer.

**Employer and internal tools.**
- **Portal:** MFA and two roles, the payroll approver and the programme owner, who sees suppressed totals. It also handles beneficiary set-up and deactivation tasks.
- **Ops console:** verification queue, ledger and state view, eligibility, support lookup and the recovery checklist, all access-logged.
- **Manual in Phase 2:** contracts, HR invite copy, reconciliation follow-up, leaver updates and PDF reports.

**Out of scope:**
- SMS reading, Account Aggregator, statement parsing and OCR;
- goal photos and a safe-to-spend figure;
- free-form AI and WhatsApp;
- tiers, coins, vouchers and referrals;
- the "Ask my employer" button, public consumer sign-up and a free app for ineligible invitees;
- HR system or payroll integrations, P-Slip and P-Provider in the efficacy build;
- debt, gig-worker and family flows;
- a Hindi interface, voice and other markets;
- the unsponsored cohort.

**Fit.** 10 build weeks plus 4 weeks of freeze, VAPT and retest, if verification and employer admin stay manual. This is subject to the named team's person-loaded estimate (G0 condition 5).

## 4. Architecture (outline)

**Components:**
- **App:** cross-platform (React Native or Flutter), with native modules for UPI hand-off.
- **Backend:** a modular monolith in whichever language the team knows best.
- **Data:**
  - managed PostgreSQL, with unique keys on award lines and an append-only signed ledger;
  - encrypted object storage with lifecycle deletion;
  - a separate research schema;
  - write-once audit storage.
- **Employer portal:** server-rendered.
- **Hosting (infra):** managed containers in an Indian cloud region.

**Security baseline:**
- OWASP ASVS level 2 for the API and MASVS for the app;
- field encryption with keys in a KMS;
- MFA and least-privilege access for staff;
- device binding;
- no ad SDKs;
- dependency scanning and static analysis in CI;
- rate limits and tested restores.

**Monitoring:** logs and metrics use pseudonymous IDs and never contain amounts. Alerts fire on:
- review-queue age;
- reconciliation gaps;
- payout failures;
- lines stuck in `alt_account_required`.

## 5. Risk register

| # | Risk | Likelihood | Impact | Mitigation | Trigger |
|---|---|---|---|---|---|
| 1 | Fewer than 3 qualifying P-Bank pilots | H | Critical | Pre-G-P discovery; 400 minimum widens the ICP; reserve employer | G0 not met by W40: the Phase 3 table |
| 2 | Payroll or privacy rejects P-Bank | M | H | Payroll workshops before pricing | G-R fails: P-Slip operational pilots, a redesign, or stop |
| 3 | No evidence method passes | M | H | G-V test; PDF statements | No cash conditioned on evidence |
| 4 | Enrolment below plan | M | H | 15% buffer; HR-verified headcount; reserve employer | Projected randomised count below 350: activate the reserve |
| 5 | The match has no worthwhile effect | M | H | Mutually exclusive CI rule | Effect ruled out: stop the match model |
| 6 | Buyers reject the minimum ACV | H | H | Indicative ranges in discovery; fixed price at G-P | Fewer than 2 renewals at the minimum |
| 7 | Data breach or privacy-wall failure | L–M | Critical | §2d controls; tester protocol | Any exposure: pause and notify |
| 8 | Breach of the advice boundary or dark-pattern rules | M | H | Matrix; locked copy | A red item found live: remove it within 24 hours |
| 9 | Runway runs out | H | H | Phase 0 funded to W40; G0 cash test of ₹2.61 crore; monthly refresh | Under 6 months of runway without meeting Go: stop or restructure |
| 10 | An employer defaults on participant payments | L–M | H | Secured funding mechanism at G0; final-settlement clause | Any missed payment: escalate under the contract and tell participants who owes what |
| 11 | The match discourages emergency withdrawals | L–M | M | Copy; survey item | A survey signal goes to ethics review |
| 12 | A VAPT finding needs a redesign | M | M | Code freeze; 2 weeks of reserved remediation; second retest | Enrolment waits; pilot fees refundable only for a launch failure on our side |
| 13 | Ethics rejects the design late | L | H | Pre-review before G0 | Fix and re-review before enrolment |
| 14 | Fixed cost ramps faster than employers arrive | M | H | Employer-count P&L; automate review before about 25 employers | Contribution below F(n) for 3 months after the first crossing |

## 6. Founder decisions

**Decided 2026-12-21:** the founder approved every row marked CHANGED or New below and reconfirmed the ₹15 lakh minimum ACV. All 14 rows are now decided. Conditional items still depend on the gates named in them.

| Decision | v3 default | Status | Reason if changed |
|---|---|---|---|
| Payout route | P-Bank (was A2) for every efficacy pilot. P-Slip (was A1) for operational pilots only. P-Provider out of the MVP | CHANGED, approved 2026-12-21 | P-Slip can no longer serve as an efficacy fallback, because it can't separate employer money from the employee's (R2 #4) |
| Commercial package | Match-only. B against A is primary; C is a secondary comparison | Accepted 2026-12-20 | — |
| Reward basis | Growth above a high-water mark of adjusted balance, capped per cycle, no carry-forward | CHANGED, approved 2026-12-21 | v2's cycle formula could pay twice for the same money (R2 #5) |
| Arm A compensation | A fixed ₹1,000 participation payment after T_3, secured. Whether all arms get it is for the statistician and ethics reviewer | CHANGED, approved 2026-12-21 | The conditional waitlist biased the primary contrast (R2 #2) |
| Segment | Current-employer tenure of 3 years or less, plus self-attested total experience of 3 years or less | Accepted 2026-12-20 | — |
| Gross or net promise | Promise the gross amount. Show an expected net only when payroll supplies an authoritative figure; otherwise show a tax caveat | CHANGED, approved 2026-12-21 | The app can't compute net pay reliably itself (R2 #10) |
| Minimum annual contract value | ₹15 lakh, covering up to 250 enrolled | Accepted 2026-12-20; reconfirmed 2026-12-21 on the new premise | Durable break-even is now 30 (automated) to 44 (manual) employers, not 29–34. ₹18 lakh would give about 20–23 (R2 #8) |
| Effect size and invitations | 20-point design. 1,930 invitations in total, at least 400 per employer, with a 15% buffer and a reserve fourth employer | CHANGED, approved 2026-12-21 | The 560 quota had almost no buffer and narrowed the ICP (R2 #6) |
| Pilot fee | ₹2 lakh hypothesis, tested at ₹1.5–3 lakh. The subsidy across 3 pilots (₹1.2–2.7 lakh) is shown explicitly | Accepted 2026-12-20 | — |
| Randomisation | Mandatory for any pilot counted as efficacy evidence | Accepted 2026-12-20 | — |
| Nominated account | Required for the research pilot, with the share of staff it excludes measured and disclosed | Accepted 2026-12-20 | — |
| Funding | ₹2.61 crore unrestricted at G0, plus Phase 0 funded to ₹45 lakh (about ₹3.06 crore in total) | CHANGED, approved 2026-12-21 | Phase 0 can run to W40, and a full post-results sales cycle is now modelled (R2 #7) |
| Participant-funding mechanism | New: G0 requires a counsel-approved mechanism securing every participant amount without the money passing through the company | New, approved 2026-12-21 | Commitments on paper weren't secured (R2 #3) |
| Ineligible invitees | New: a polite decline and a consumer waiting list; no free app in the MVP | New, approved 2026-12-21 | The free app was unscoped and uncosted (R2 #11) |

# DOC: docs/product/README.md
# Finance 101: product documentation

Finance 101 (working name) is an India-first savings coach. Employers sponsor it so that early-career staff can build an emergency fund in a savings account they already own. When an employee grows that fund, their employer adds a capped match. Finance 101 never holds anyone's money, and the coach follows fixed scripts with no free-form AI.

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
| **Nominated account** | A savings account in the employee's own name that is not their salary account. The emergency fund lives here |
| **Cycle and T_k** | One payday-to-payday period. T_k is cycle k's balance cutoff, 7 days after payday |
| **AB (adjusted balance)** | The nominated account's balance minus the employer credits identified since the baseline |
| **H (high-water mark)** | The highest adjusted balance already rewarded. The match applies only to growth above H, so the same money can't earn twice |
| **Arms A, B and C** | Pilot groups. A gets reminders plus a fixed ₹1,000 participation payment. B gets a 50% match capped at ₹500 a cycle. C gets B plus a ₹500 starter |
| **G0** | The go/no-go gate at the end of Phase 0: three signed and secured pilots, all opinions in, and the cash in the bank |
| **Programme owner** | The HR person who runs the programme at an employer. Sees aggregate reports only |
| **Payroll approver** | The employer's payroll or finance person who approves payment files |
| **Ops reviewer** | Our staff member who checks bank-statement evidence |

## Diagrams

All diagrams are written in [Mermaid](https://mermaid.js.org/) and render directly on GitHub. Each document keeps its diagrams next to the text they explain.

## How these docs were made

Four writer agents each drafted part of the set from plan v3 and the exploration summary. The orchestrator checked them for consistency and checked that every diagram renders. Sol (GPT 5.6) then reviewed them independently against the plan, and the orchestrator applied the fixes Sol found.

# DOC: docs/product/01-product-overview.md
# Finance 101: product overview

Purpose: explain what Finance 101 (working name) is, who it serves, how it makes money, how rewards work, and what it will never do.

Source: plan v3 §0.1, §1 (Phase 0–3), §2a, §2b, §2c, §2e, §2f, §3, §6; exploration summary §1, §3, §4, §5, §7, §8 (§8 overrides earlier sections; plan v3 wins on any conflict).

---

## 1. Vision and problem

**Vision.** Every young salaried worker in India has a first emergency fund of their own, in their own bank account, built one payday at a time.

**The problem.** People in their first job are paid once a month, and the money is gone before the month ends. UPI makes small spending effortless. Many also send money home. When a surprise cost lands (a phone repair, a medical bill, a gap between jobs), they have no buffer. The usual answers are an instant-loan app, a credit card balance or a family loan.

The tools on offer do not fix this well:
- **Retirement products** (EPF, NPS) are locked away. They are not money you can use next week, so Finance 101 is framed as *liquid emergency money*, never retirement (exploration summary §3).
- **Consumer saving apps** that grew fast mostly earn money from something else: gold spreads, lending, or referrals. That pulls them away from plain saving (exploration summary §1).
- **New-account neobanks** ask people to move their money to a new place. Fi's wind-down in 2026 showed the risk of that model (plan v3 §2g, S1).

**What Finance 101 does.** It is a scripted savings coach. On payday it asks the user to move an amount they chose into a savings account in their own name. Their employer adds a match on real growth in that account. The money never leaves the user's own bank account, and the company never holds it (plan v3 §2a).

**The research question.** The first product is also a pre-registered study. It asks whether an employer match on top of reminders makes more people build a first buffer of at least ₹1,500 over three paydays (plan v3 §2f). The commercial case depends on the answer. See [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

## 2. Who it is for

### 2.1 Launch order: employer-first

Finance 101 is one app with two ways in (exploration summary §7). Round 2 set the order (exploration summary §8, confirmed 2026-12-19):

1. **Employer-first.** The first 2–3 funded employer pilots supply the first users. Plan v3 requires three signed efficacy pilots on P-Bank, plus a reserve fourth employer, before any build starts (G0, plan v3 §1).
2. **Consumer app invite-only.** The consumer side stays invite-only and cheap to run until employer revenue, retention and cost to serve are known. Public consumer sign-up is out of the MVP (plan v3 §3).
3. **Paid consumer tier as a fallback only**, under the revenue covenant (service fees only). Plan v3 tests it only if the match model stops and retention supports it (plan v3 §1, Phase 3).

Invitees who do not qualify get a polite decline and can join a waiting list for a later consumer launch. They do not get a free app in the MVP (plan v3 §2f, §6). Leavers are different: someone who leaves their employer keeps their account free; only the match stops, and the employer link is removed 90 days later (plan v3 §2a).

### 2.2 Segment and ideal customer

| | Definition | Source |
|---|---|---|
| **End user** | First-job salaried staff: current-employer tenure of 3 years or less (HR-verified) and self-attested total full-time experience of 3 years or less; aged 18+; holds a savings account in their own name that is not the salary account | Plan v3 §2f, §6 |
| **Employer** | Tech or services firms with 200–2,000 staff, monthly payroll, a fixed payroll input cut-off and a named benefits owner | Exploration summary §8; plan v3 step 0.2 |
| **Efficacy-pilot employer** | As above, with at least 400 HR-verifiable staff of 3 years' tenure or less, so it can send at least 400 invitations | Plan v3 step 0.2, §2f |

If about half of staff have 3 years' tenure or less **[assumption — verify]**, the 400-invitation minimum needs roughly 800 staff. Three employers together need about 3,860 staff (plan v3 §2f). One large firm and two mid-sized ones works.

The second-account rule is a research rule only. The pilot reports the share of invitees it excludes (plan v3 §2f).

### 2.3 Personas

These personas are illustrative. The employee persona is adapted from the exploration (exploration-product §1). The two employer personas follow the roles in plan v3 §2a and §3.

**Riya, 23, Employee.** Eight months into her first job at a 600-person IT services firm. Take-home of about ₹35,000, of which she sends ₹8,000 home. She hits zero by the 25th most months. She has a second savings account from college that she barely uses.
- *Job to be done:* stop running out before payday, and have something put aside for a surprise.
- *Fears:* that HR will see her finances; that the app will push loans or investments; that saving money means she can't touch it.
- *Moment of truth:* the 48 hours after salary lands.
- *What Finance 101 gives her:* a payday nudge with three buttons, a fund she can name, a match from her employer on real growth, and a clear screen saying what her employer sees and never sees.

**Priya, 34, Programme owner (HR).** Benefits lead at the same firm. Owns the wellness budget and the employee-experience survey. Attrition among first-year staff is a known problem.
- *Job to be done:* offer a benefit that new joiners notice and value, with a clean privacy story and no admin burden on her team.
- *Fears:* being blamed for a data leak; a programme that managers misuse; a benefit that looks like a loan product.
- *What Finance 101 gives her:* an employer portal with suppressed totals only (minimum cell size 25), a generic invite to send, and a report at the end of the pilot.

**Vikram, 41, Payroll approver.** Payroll and finance manager. Runs the monthly payroll against a fixed input cut-off.
- *Job to be done:* pay what is owed, on time, with an audit trail, and nothing that breaks the payroll run.
- *Fears:* files sent by email; account numbers sitting on shared drives; unclear tax treatment; surprise costs.
- *What Finance 101 gives him:* a once-only beneficiary set-up, a monthly file of beneficiary references and gross amounts generated on demand through a 48-hour single-use link, and a status-file upload that we reconcile (plan v3 §2d).

Two internal roles also appear across the docs: the **Ops reviewer**, who checks statement evidence, and **Support**, who answers disputes and runs recovery. See [03-user-journeys.md](03-user-journeys.md).

## 3. The offer and USP

**One line:** "Build your first emergency fund; your company adds a fixed match; the money never leaves your account." (exploration summary §3)

What makes it different:

1. **The employer pays, the user keeps.** The employer funds the match and pays our service fee. The user's money stays in a savings account in their own name. The company never holds user money (plan v3 §2a).
2. **Nothing to sell.** No lending, investment, insurance, adviser-referral or spending-linked commission (the covenant, §4 below). There is no product we are trying to move the user towards.
3. **Rewards only for real growth.** The match is paid only on growth above a high-water mark, checked against bank-generated statements. The same rupee can't earn twice (plan v3 §2b).
4. **A privacy wall the employer can't see over.** Payroll learns who is enrolled and the award amounts, because it must pay them. Nobody at the employer sees balances, transactions, withdrawals or app usage. Reports are totals with a minimum cell size of 25 (plan v3 §2d, §2f; exploration summary §7).
5. **A coach that can't overstep.** The MVP coach is scripted flows with fixed buttons. No free text reaches any model, so it cannot drift into investment advice (plan v3 §2c).

### 3.1 Positioning

```mermaid
mindmap
  root["Finance 101"]
    Who["Who it serves"]
      Emp["First-job staff, 0-3 years"]
      Firms["Tech and services firms, 200-2,000 staff"]
      HR["HR programme owner"]
      Pay["Payroll approver"]
    Value["What users get"]
      Nudge["Payday nudge with three buttons"]
      Jar["Named emergency fund"]
      Match["Employer match on growth"]
      Lessons["Short reviewed lessons"]
    Trust["Why they trust it"]
      Own["Money stays in their own account"]
      Wall["Employer sees totals only"]
      NoSell["Nothing to sell, no commissions"]
      Script["Scripted coach, no free-form AI"]
    Money["How we earn"]
      Fee["Transparent employer service fee"]
      Fallback["Paid consumer tier as a fallback only"]
    Not["What we avoid"]
      NoChance["No chance-based rewards"]
      NoGuilt["No guilt or loss alerts"]
      NoHold["Never hold user money"]
```

### 3.2 How it compares

The lessons below come from the exploration's review of Indian and global apps. Market facts are carried from plan v3 §2g. Claims about Walnut, Money View, Mint, Cleo and Digit are listed in plan v3 §2g as unverified **[assumption — verify]** and must be rechecked before use in a pitch.

| App | What it does well | Where it falls short for our user | Ease-of-use lesson we take |
|---|---|---|---|
| **Jar** (India) | About 35M users and profitable (S3, S4). The core habit is a small daily save through UPI AutoPay | Saves into digital gold, with GST and a buy/sell spread; "spin" mechanics | Make the first save the last step of onboarding. Keep the habit a few seconds long |
| **Fi** (India) | Smart saving rules inside a neobank | Wound down banking on its platform in 2026; accounts moved to another bank (S1, S2) | Work on top of the account the user already has. Never ask them to move their money |
| **Walnut, Money View, Mint** (India) | Expense tracking from SMS | Pivoted to lending or shut down **[assumption — verify]** | Revenue from credit referrals pulls a savings app away from saving |
| **Cleo** (US/UK) | Chat coach with personality | Settlement with the FTC over cash advances and subscriptions **[assumption — verify]** | Personality helps. Fees that are hard to escape destroy trust |
| **Monzo Pots, Qapital** (UK/US) | Labelled pots; automatic rules | Not available in India; not employer-funded | Labelled money works. Let the user name the fund |
| **YNAB** (US) | Detailed budgeting | Categorising every transaction keeps only committed users | Don't make the user log spending |
| **Digit** (US) | Automatic saving | Automatic pulls caused bounced payments **[assumption — verify]** | The user confirms every move. Nothing is pulled automatically |

**Our position.** Jar owns the consumer habit loop, so a pure consumer coach is weak (exploration summary §3). Finance 101 competes on a different axis: employer money as the reward, the user's own account as the vault, and no conflict of interest in how we earn.

## 4. Business model

### 4.1 The revenue covenant

Plan v3 step 0.1 requires a board policy adopting this covenant word for word. It can change only by a recorded founder resolution:

> "Revenue comes only from transparent employer or consumer service fees. We never sell user data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission."

Everything below follows from it. Brand-funded vouchers and adviser referrals are off the roadmap; bringing back anything like them would need an explicit founder decision (exploration summary §4, §8).

### 4.2 Who pays for what

| Money | Who pays | Where it goes | Our revenue? |
|---|---|---|---|
| Service fee (annual contract) | Employer | Us | Yes |
| Pilot fee | Employer | Us | Yes |
| Match, starter, participation payments, tax and on-cost | Employer | Straight to the participant's nominated account under P-Bank, or through payroll | **No.** It never passes through our accounts (plan v3 §2e) |
| Paid consumer tier (fallback only) | Consumer | Us | Yes, if ever launched |

Before enrolment, every employer obligation to participants must be secured by a mechanism that regulatory and tax counsel approve, without the money passing through the company (plan v3 §2e). The company never pays participant amounts from its own funds. See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

### 4.3 Price and economics (modelling assumptions)

All figures are modelling assumptions in plan v3 §2e. No fixed price is shown to any prospect, and no contract is signed, before the pricing gate G-P closes (plan v3 §1).

- **Minimum annual contract value (ACV):** ₹15 lakh, covering up to 250 enrolled staff; ₹200 a month for each extra enrolled employee. The founder reconfirmed this floor on 2026-12-21 (plan v3 §6).
- **Pilot fee:** a ₹2 lakh hypothesis, tested at ₹1.5–3 lakh. Pilots run at an explicit subsidy; they buy evidence, not runway.
- **Employer's total yearly cost** at steady state: about ₹19.5–20.2 lakh, being the ACV plus an expected ₹4.5 lakh of match and on-cost.
- **Durable break-even:** about 30 employers if statement review is automated, 44 if it stays manual. The practical target is to automate review before about 25 employers.

Detail, sensitivity tables and the cash model sit with the delivery plan: see [08-delivery-roadmap.md](08-delivery-roadmap.md).

## 5. The reward system

### 5.1 Principles

- **Reward real growth, not activity.** Cash is paid only on balance growth checked against bank-generated evidence. Nothing gets cash value until the saving can be verified externally (exploration summary §4).
- **No chance.** No entry fee, stake, pooled money, random winner, spin or variable prize. The Online Gaming Act 2025 bans online money games (plan v3 §2g, S5); lottery and prize-chit laws are for counsel at G-L1 (plan v3 §2c).
- **Withdrawals are fine.** Using the fund in an emergency is success, not failure. Withdrawals are never questioned and never reverse an earned award (plan v3 §2b).
- **No guilt.** No loss alerts, no shaming copy, no late-night streak warnings. Nudges are checked against the 2023 dark-patterns guidelines at G-L1 (plan v3 §2c).
- **No rewards for spending.** No coins, vouchers or merchant offers (plan v3 §3 out of scope).

### 5.2 The employer match

The match is the only cash reward in the MVP. It is computed on the **adjusted balance (AB)**: the nominated account's balance minus employer credits identified on statements. The **high-water mark (H)** starts at AB at the baseline and only rises (plan v3 §2b).

For each cycle k, at cutoff T_k:
- growth G_k = AB at T_k − H_{k−1}
- match = min(cap, 50% × max(0, G_k))
- H_k = max(H_{k−1}, AB at T_k)

What this means for the user:
- **Save steadily, earn steadily.** Saving ₹1,000 each cycle earns ₹500 each cycle at a ₹500 cap.
- **The same money can't earn twice.** If they withdraw ₹500 and later put it back, the put-back money earns nothing until the fund passes its previous high. The app explains this plainly.
- **Growth above the cap is not carried forward.** This keeps the employer's cost predictable. Carry-forward is an option the founders can add later.
- **The promise is gross.** The app shows "₹X from your employer, before tax". It shows an expected net figure only when payroll supplies an authoritative calculation (plan v3 §2a, §6).

### 5.3 Pilot arms

In the pilot, participants are randomised individually at A:B:C = 2:2:1 (plan v3 §2f):

| Arm | What they get |
|---|---|
| **A** | The app and payday reminders, plus a fixed participation payment of ₹1,000 after T_3, whatever they saved |
| **B** | The app and reminders, plus a 50% match on growth above H, capped at ₹500 a cycle. This is the default commercial package |
| **C** | B, plus a ₹500 starter in the first payroll after enrolment |

Arm C tests the regressive-match concern raised in round 2: lower earners may be unable to save and so get no match (exploration summary §8). Results are reported by pay band.

### 5.4 Non-cash progress

- **Milestones** at 1 month and 3 months of the user's essential costs.
- **A monthly payday streak** with one flex month every six months and no loss alerts (plan v3 §3). Plan v3 changes the exploration's weekly streak to monthly, to match monthly payroll.
- A withdrawal gets "This is what it's for".

Tiers, coins, vouchers and referrals are out of the MVP (plan v3 §3). See the deferred roadmap in [02-features.md](02-features.md#8-later-roadmap-deferred-features).

## 6. North star and key metrics

### 6.1 North star

**Participants with a verified contribution streak into their nominated account**, tracked as four stages (exploration summary §5, §8):

```mermaid
flowchart LR
  Create["Buffer created"] --> Last["Buffer lasts"]
  Last --> Draw["Drawdown, an emergency use"]
  Draw --> Rebuild["Rebuilt above the previous high"]
  Rebuild --> Last
```

Only contributions shown on bank-generated evidence count. A drawdown is not a failure. Net financial improvement stays a research outcome until it can be verified.

Proposed (not yet decided): for reporting, a "verified contribution" in a cycle means the cycle's accepted evidence shows AB at T_k above AB at T_{k−1}. This uses balance change, not H, so it measures behaviour rather than award eligibility.

### 6.2 The research outcome

The registered primary outcome is separate from the north star (plan v3 §2f): **AB at T_3 minus AB at baseline is at least ₹1,500**, comparing arm B with arm A as an intention-to-treat risk difference. The threshold is to be confirmed from discovery data before registration. The decision rule (Go, Inconclusive, Effect ruled out) is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

### 6.3 Supporting metrics

| Metric | Why |
|---|---|
| Share of participants with any positive growth at T_1 | Early sign of habit (a registered secondary outcome) |
| Share reaching 1 month and 3 months of essential costs | Milestone progress |
| Payday nudge response: Move, Half, Skip, Done, It failed | Habit loop health |
| Drawdown and rebuild events | The fund being used as intended |
| Take-up and growth by pay band | Regressivity check |
| Evidence submission rate per cycle | Data quality and fairness of the comparison |

### 6.4 Guardrails and business metrics

- **Guardrails:** nudge opt-outs; complaints; any breach of the advice boundary; the share of participants who say they borrowed to save (10% or more goes to ethics review); credible reports of pressure to enrol (plan v3 §2f stopping rules).
- **Operational:** award lines wrong in a cycle (more than 2% pauses matches); review minutes per submission; tickets per participant; employer admin hours (plan v3 Phase 2, step 2.5).
- **Commercial:** qualified pitches to signatures; renewals at or above the minimum ACV; gross margin at the renewal price (Go requires at least 60%, plan v3 §1 Phase 3).

## 7. What we will never do

These are product commitments, drawn from plan v3 and the exploration summary. Several are also legal positions that counsel must confirm at the opinion gates.

1. **Never hold user money.** Employer money never enters our accounts. We never see a PIN or OTP (plan v3 §2a).
2. **Never earn from what users buy or borrow.** No lending, investment, insurance, adviser-referral or spending-linked commission. Never sell user data or attention (the covenant, plan v3 step 0.1).
3. **Never give investment advice.** No product picks, no naming a bank, fund or scheme, no risk profiling. Off-script questions get a fixed reply pointing to a SEBI-registered adviser, with no referral (plan v3 §2c).
4. **Never run free-form AI in the MVP.** No free text reaches any model (plan v3 §2c).
5. **Never use chance.** No lotteries, spins, prize draws or variable prizes (exploration summary §4; plan v3 §2c).
6. **Never use vouchers, referrals or coins** (plan v3 §3).
7. **Never show individuals to the employer.** Totals only, minimum cell size 25. Sponsorship stays out of performance and management processes (plan v3 §2d, §2f; exploration summary §7).
8. **Never question a withdrawal,** or reverse an earned award because of one (plan v3 §2b).
9. **Never guilt or trick.** No loss alerts, no dark patterns, no nagging (plan v3 §3; exploration summary §1).
10. **Never ask for an OTP, PIN or password,** and never call users. Support lives only in the app (plan v3 §2d).
11. **Never let an earned award lapse by default.** An award may lapse only if tax and employment counsel explicitly permit it for that award type, and only after the alternate-account and final-settlement routes are exhausted (plan v3 §2a).
12. **Never stop the pilot early because the match appears to be working** (plan v3 §2f).

## 8. Where to read next

- Feature specs and acceptance criteria: [02-features.md](02-features.md)
- Step-by-step journeys for each role: [03-user-journeys.md](03-user-journeys.md)
- System design: [04-architecture.md](04-architecture.md)
- Security, privacy and the privacy wall: [05-security-privacy.md](05-security-privacy.md)
- Payout routes, award states and reconciliation: [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md)
- Pilot design, outcomes and decision rule: [07-pilot-and-analytics.md](07-pilot-and-analytics.md)
- Phases, gates and timeline: [08-delivery-roadmap.md](08-delivery-roadmap.md)

# DOC: docs/product/02-features.md
# Finance 101: MVP feature specification

Purpose: define every MVP feature by surface, with its behaviour and testable acceptance criteria, plus the coaching limits, copy rules, scope boundaries and the deferred roadmap.

Source: plan v3 §3 (MVP spec), §2a (money flow and states), §2b (verification and reward basis), §2c (SEBI coaching matrix), §2d (privacy, payroll files, recovery), §2f (eligibility, arms, allocation); exploration summary §1, §2, §4, §8.

---

## 1. How to read this spec

- Features are numbered by surface: **E** for the employee app, **P** for the employer portal, **O** for the ops console.
- Each feature has a **purpose**, its **behaviour**, and **acceptance criteria (AC)**. Phase 1 exits only when the plan v3 §3 flows pass acceptance testing with fake data (plan v3 §1).
- Detail plan v3 does not decide is labelled **Proposed (not yet decided)**.
- All copy is subject to counsel sign-off and the G-L1 locked copy library (plan v3 §2c).
- Journeys: [03-user-journeys.md](03-user-journeys.md). Components: [04-architecture.md](04-architecture.md).

## 2. Feature map

```mermaid
flowchart TB
  subgraph App["Employee app"]
    E1["E1 Invite and sign-up"]
    E2["E2 Emergency Fund jar"]
    E3["E3 Nominate an account"]
    E4["E4 Baseline check and arm reveal"]
    E5["E5 Payday nudge"]
    E6["E6 Cycle statement check"]
    E7["E7 Progress and streak"]
    E8["E8 Lessons and scripted coach"]
    E9["E9 Settings, privacy and recovery"]
  end
  subgraph Portal["Employer portal"]
    P1["P1 Access, MFA and two roles"]
    P2["P2 Beneficiary set-up and deactivation"]
    P3["P3 Payroll file and status upload"]
    P4["P4 Suppressed totals report"]
  end
  subgraph Ops["Ops console"]
    O1["O1 Verification queue"]
    O2["O2 Ledger and state view"]
    O3["O3 Eligibility"]
    O4["O4 Support lookup and disputes"]
    O5["O5 Recovery checklist"]
    O6["O6 Access logging"]
  end
  E1 --> E2 --> E3 --> E4 --> E5
  E5 --> E6
  E6 --> O1
  O1 --> O2
  O2 --> P3
  P3 --> O2
  E3 --> P2
  O2 --> E7
  O2 --> P4
  O3 --> E1
  E9 --> O5
```

## 3. Employee app

### E1. Invite and sign-up

**Purpose.** Let an invited employee join, prove eligibility and give separate consents before anything is shared.

**Behaviour** (plan v3 §3 item 1, §2f):
- Entry by an employer link and code from a generic HR invite.
- Phone login with an auto-filled code.
- An 18+ check and a work-email check.
- Self-attested total experience of 3 years or less; tenure is HR-verified.
- A layered notice, then **four separate consents**: terms, sponsorship sharing, research, notifications.
- A "What your employer sees and never sees" screen before enrolment.
- Ineligible invitees get a polite decline and can join the consumer waiting list. No free app in the MVP.

**Acceptance criteria:**
1. A user without a valid employer link and code cannot create an account.
2. A user who declares an age under 18 cannot proceed.
3. Each of the four consents is a separate, unticked control. Declining the research or sponsorship-sharing consent blocks enrolment in the pilot but not reading the notice.
4. The "What your employer sees and never sees" screen is shown, and acknowledged, before the enrol action is enabled.
5. A user who fails eligibility sees the decline screen with a waiting-list option, and no enrolment record or award line is created.
6. Every consent grant and change produces an audit-log event (plan v3 §2d).

### E2. Emergency Fund jar

**Purpose.** One labelled goal with a clear target, set up by tapping.

**Behaviour** (plan v3 §3 item 2):
- One jar, named "Emergency Fund" by default. The user can rename it. No photo.
- Essential costs come from presets. Targets for 1 and 3 months are worked out on the device.
- The user picks their payday and their plan amount from presets.

**Acceptance criteria:**
1. The jar can be renamed; no image upload control exists anywhere in the flow.
2. The 1-month and 3-month targets equal 1× and 3× the sum of the selected essential-cost presets, and the calculation runs on the device.
3. The plan amount can be chosen without typing.
4. The app never proposes an amount derived from salary (amber in the matrix, §6) unless counsel approves it at G-L1.

### E3. Nominate an account

**Purpose.** Bind the fund to an account the user owns, so awards land correctly and evidence can be checked.

**Behaviour** (plan v3 §2a, §2b, §2d):
- A savings account in the user's own name, not the salary account, checked by in-house name match against the statement. A penny-drop or verification vendor is used only if G-L3 approves it **[assumption — verify]**.
- **Destination binding.** Where the user's UPI app supports paying to account number and IFSC **[assumption — verify]**, the UPI destination is built from the verified account details. A VPA the user enters is accepted only if the G-V harness has shown a binding method that proves payments *to* the VPA land in the nominated account.
- One participant per account (keyed hash of account number and IFSC). A change restarts verification with a 7-day hold.

**Acceptance criteria:**
1. A second participant nominating an account whose keyed hash already exists is rejected, across all employers.
2. A name mismatch blocks nomination and offers support, never a manual override by the user.
3. A test credit *from* a VPA is never accepted as binding proof.
4. After an account or VPA change, the app shows the 7-day hold, payouts continue to the account already verified, and notices go to the old device and email.
5. Under P-Bank, the account details reach the employer only once, at beneficiary set-up (P2).

### E4. Baseline check, randomisation and arm reveal

**Purpose.** Capture the starting balance on evidence, then assign the arm without anyone predicting or choosing it.

**Behaviour** (plan v3 §3 item 4, §2f):
- The user uploads a bank-generated statement covering the onboarding date (evidence standard as in E6).
- After acceptance, the app reveals the arm from the statistician's pre-generated blocks, stratified by employer and 4 pay bands, at A:B:C = 2:2:1.
- The app then shows the plan screen for the user's arm, and the first save is the last onboarding step.

**Acceptance criteria:**
1. No arm is revealed, and no allocation is consumed, before baseline evidence is in an accepted state.
2. Every reveal writes an audit-log event (plan v3 §2d "allocation reveals").
3. The allocation sequence is not readable by staff, reviewers or the app before reveal (concealed allocation, plan v3 Phase 1 work package).
4. Enrolment opens only within the 14-day window starting the day after a payday.
5. The plan screen copy differs by arm and states the arm's terms exactly as in the registered consent.

### E5. Payday nudge

**Purpose.** Turn payday into a few-second habit: one prompt, one tap, the move made in the user's own UPI app.

**Behaviour** (plan v3 §3 item 5):
- A local notification on the user's payday. The lock-screen text says "It's payday" and shows no amount.
- Choices: **[Move ₹X]**, **[Half]**, **[Skip]**.
- On Android the app opens the UPI app with the bound destination. On iOS it shows details to copy.
- On return: **[Done]**, **[It failed]**, **[Later]**.
- The app never pulls or holds money, or sees a PIN or OTP (plan v3 §2a).

**Acceptance criteria:**
1. No amount, employer name or balance appears in the notification payload or lock-screen text.
2. Skip is always available and is never followed by a guilt message or a second prompt the same day.
3. On Android, the UPI hand-off pre-fills the verified destination; the user cannot edit it into a different payee inside our app.
4. Self-reported Done never creates an award line. Awards come only from accepted evidence (E6, O1).

### E6. Cycle statement check

**Purpose.** Collect the evidence for the award and the research outcome.

**Behaviour** (plan v3 §3 item 6, §2a, §2b):
- After each cutoff T_k (payday + 7 days), the app asks for a guided statement upload. Evidence is due by T_k + 5. Late evidence is accepted until T_{k+1}; its award is paid a cycle later and flagged.
- **Evidence standard:** a bank-generated statement, preferably a downloaded PDF, showing a masked account number matching the nominated account, the holder's name, a date range covering the cutoff, the closing balance and the transactions. Single-line crops are rejected.
- Metadata is stripped on upload.
- At T_3, the app requests one statement running from baseline to T_3. T_3 evidence is accepted until T_3 + 14.
- Arms B and C then see the gross award and its pay date. Expected net is shown only when payroll supplies it; otherwise: "Tax is deducted as your payroll applies it".

**Acceptance criteria:**
1. Uploaded files are stored with per-object encryption in India and are never downloadable by reviewers (plan v3 §2d).
2. The award screen shows "₹X from your employer, before tax" and never a computed net figure unless payroll supplied it.
3. Late submissions after T_k + 5 and before T_{k+1} are accepted and flagged; after T_{k+1} the cycle earns nothing and growth is measured at the next cutoff against the last H.
4. Arm A participants see no match figure; they see the fixed participation payment terms.

### E7. Progress and streak

**Purpose.** Reward consistency and treat a withdrawal as the fund doing its job.

**Behaviour** (plan v3 §3 item 7):
- Fund growth, with milestones at 1 and 3 months of essential costs.
- A **monthly payday streak** with one flex month every six months and no loss alerts.
- A withdrawal gets "This is what it's for". The app explains plainly that money put back after a withdrawal isn't matched again until the fund passes its previous high.

**Acceptance criteria:**
1. Balances shown come from accepted evidence, not self-reports, and are labelled with the statement date.
2. No notification or screen warns of losing a streak.
3. A missed month consumes the flex month automatically if one is available. Proposed (not yet decided): a month counts toward the streak when the user tapped Done or the cycle evidence shows AB growth.
4. The withdrawal message appears whenever accepted evidence shows AB below H, with the high-water explanation.
5. Earned awards are never shown as reversed because of a withdrawal.

### E8. Lessons and scripted coach

**Purpose.** Teach the basics at the right moment, and coach without ever giving advice.

**Behaviour** (plan v3 §3 item 8, §2c):
- 8–12 reviewed 2-minute lessons, in English and Hinglish. Each is factual, reviewed and dated.
- The coach is scripted flows with fixed buttons. No free text reaches any model.
- At most 3 nudges a week, respecting quiet hours.
- Off-script questions get the fixed reply: "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees".

**Acceptance criteria:**
1. No free-text input in the coach is sent to any language model or third party.
2. A rate limiter blocks a fourth proactive nudge in any rolling 7-day window. Proposed (not yet decided): quiet hours of 21:00–09:00 local time, user-adjustable.
3. Every lesson displays its review date, and only lessons with counsel sign-off are published.
4. No lesson, button or reply names a bank, fund, scheme or insurer.

### E9. Settings, privacy and recovery

**Purpose.** Give the user control over their data and a safe way back in.

**Behaviour** (plan v3 §3 item 9, §2d):
- Notifications, language, consent withdrawal, data download, deletion, support and recovery.
- A permanent note: we never ask for an OTP, PIN or password.
- The account continues free after the user leaves the employer.
- Recovery follows plan v3 §2d: a lost device on the same number gets 72 hours read-only and a 7-day freeze on account and VPA changes; a new number needs the old device, or a web form with an email code and a fresh statement. Payouts keep going to the verified account.

**Acceptance criteria:**
1. Withdrawing research consent stops research data collection but keeps earned awards and any participation payment due (plan v3 §2f).
2. A deletion request erases account data within 30 days; audit and research records follow the retention rules in [05-security-privacy.md](05-security-privacy.md).
3. The anti-phishing note is visible on the settings and support screens at all times.
4. During the 72-hour read-only period, no setting, account or VPA change is possible.

## 4. Employer portal

The portal is server-rendered, with MFA and two roles (plan v3 §3, §4).

### P1. Access, MFA and two roles

**Behaviour.** Two roles: the **Programme owner (HR)**, who sees suppressed totals; and the **Payroll approver**, who handles beneficiary set-up, files and status.

**Acceptance criteria:**
1. Login requires MFA for every user.
2. The Programme owner cannot see any individual record, name list or award line.
3. The Payroll approver sees only what payroll needs: employee ID, name, cycle, award type, gross amount and beneficiary reference.
4. Each employer receives a monthly report of its own portal access (plan v3 §2d).

### P2. Beneficiary set-up and deactivation tasks

**Purpose.** Let employer finance add each participant's account once, safely, and remove it when no longer needed.

**Behaviour** (plan v3 §2d): the portal issues a one-time link (never email) with name, account number, IFSC and employee ID. The employer adds the beneficiary in its bank portal and confirms. It deactivates the beneficiary within 30 days of programme exit or an account change, and confirms.

**Acceptance criteria:**
1. Account details are shown once per participant per set-up and never included in monthly files.
2. Each task has a confirm action; unconfirmed tasks surface as overdue.
3. Deactivation tasks are raised automatically on exit or account change.

### P3. Payroll file and status upload

**Purpose.** Hand payroll an approvable file each cycle and take back what happened.

**Behaviour** (plan v3 §2a, §2d): an on-demand, watermarked file, never emailed. Under P-Bank, lines carry beneficiary references and a fixed narration of programme code and cycle. The approver uploads the status file, which we parse, reconcile and delete.

**Acceptance criteria:**
1. A file link fails after 48 hours or after one use per approver.
2. No account number appears in any monthly file.
3. A reconciliation gap blocks generation of the next file (plan v3 §2a invariants).
4. The uploaded status file is deleted after parsing.
5. The deletion confirmation is required before the next approval.

### P4. Suppressed totals report

**Behaviour.** Totals only, minimum cell size 25, suppression enforced in code. Pay-band results are pooled across employers (plan v3 §2d, §2f).

**Acceptance criteria:**
1. Any cell with fewer than 25 people is suppressed. Proposed (not yet decided): complementary suppression, so no cell can be derived by subtraction.
2. Reports never show balances, transactions, withdrawals or app usage at any level below the suppression threshold.
3. In Phase 2, reports are produced manually as PDFs (plan v3 §3).

## 5. Ops console

All ops actions are access-logged (plan v3 §3).

### O1. Verification queue

**Purpose.** Review evidence accurately, blind to arm, with fraud controls.

**Behaviour** (plan v3 §2b): no-download viewer with watermarks; counterparty masking where the format allows; counterparty names never extracted. Reviewers don't see arm labels. Global duplicate detection by file hash, image fingerprint and keyed hashes of transaction references. A second reviewer checks flagged items. Seeded submissions with known ground truth enter monthly in Phase 2.

**Acceptance criteria:**
1. The arm label is not visible anywhere in the reviewer's view.
2. A duplicate file or transaction reference across any user or employer is flagged before acceptance.
3. Flagged items cannot be accepted without a second reviewer.
4. Review minutes are recorded per item.

### O2. Ledger and state view

**Purpose.** Compute awards and track every line to a terminal state.

**Behaviour.** The high-water engine (plan v3 §2b) and the current-state model with exactly the award states in plan v3 §2a, from `computed` to the terminal states such as `credited`. Entries are append-only and signed. Detail: [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

**Acceptance criteria:**
1. The engine reproduces every plan v3 §2b worked example exactly.
2. At most one line per employee, cycle and award type.
3. Corrections post a negative entry and a new referencing line; no line is ever edited.
4. `lapsed` is unreachable unless G-L2 permits it for that award type.

### O3. Eligibility

**Purpose.** Apply HR-verified tenure and the self-attestation consistently. **AC:** eligibility decisions record their basis; leavers stop earning for cycles closing after their last working day.

### O4. Support lookup and disputes

**Purpose.** Answer questions and disputes in-app. **AC:** disputes are answered within 5 business days; support never requests an OTP, PIN or password; support tickets never contain evidence images (plan v3 §2a, §2d).

### O5. Recovery checklist

**Purpose.** Restore access safely. **AC:** recovery is run from a scripted checklist, never by phone, and each step is logged (plan v3 §2d).

### O6. Access logging

**Purpose.** Make every sensitive action traceable. **AC:** every event in the plan v3 §2d audit-log list is written with no direct identifiers to write-once storage in India.

## 6. SEBI coaching matrix

All coach scripts, lessons and support replies follow this draft matrix, which G-L1 must settle (plan v3 §2c). Whether emergency-fund coaching that touches no securities falls outside SEBI's adviser rules is itself **[assumption — verify]**. In the MVP only **green** items ship; amber items need counsel approval first; red items are never built.

| Use case | Green | Amber | Red |
|---|---|---|---|
| Fund target | Arithmetic on costs the user picks; "guides often suggest 3–6 months" | A target based on the user's situation | Any product link |
| Payday amount | The user's own amount, half of it, or skip | An amount the app proposes from salary | Splitting money across products |
| Where to keep it | "A savings account in your name you can use any time" | A neutral explainer of account categories | Naming a bank, fund or scheme |
| Lessons | Factual, reviewed and dated | Explaining the tax regimes | Tax-saving product picks or insurance |
| Off-script questions | "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees" | Human support applying this matrix | Free-form AI or risk profiling |

If a red item is found live, it is removed within 24 hours (plan v3 §5, risk 8).

## 7. Notification and copy rules

**Notifications:** push and lock-screen text is generic, with no amounts, names or employer; SMS only for login codes; at most 3 proactive nudges a week with quiet hours; no WhatsApp (plan v3 §2d, §3).

**Copy:**
- Promise the gross amount only (E6).
- No guilt, shame, urgency or loss framing; nudges are reviewed against the 2023 dark-patterns guidelines at G-L1 (plan v3 §2c).
- Withdrawals: "This is what it's for". Never ask why.
- Never use "verified" claims if G-V fails (plan v3 §1). Proposed (not yet decided): never describe the fund as "locked".
- We never ask for an OTP, PIN or password, and never call.
- Only claims on counsel's schedule of permitted claims may appear in marketing or the app (plan v3 §2c).
- Languages: English and Hinglish. A Hindi interface is out of scope.

## 8. Out of scope for the MVP

From plan v3 §3, unchanged:
- SMS reading, Account Aggregator, statement parsing and OCR.
- Goal photos and a safe-to-spend figure.
- Free-form AI and WhatsApp.
- Tiers, coins, vouchers and referrals.
- The "Ask my employer" button, public consumer sign-up, and a free app for ineligible invitees.
- HR system or payroll integrations; P-Slip and P-Provider in the efficacy build.
- Debt, gig-worker and family flows.
- A Hindi interface, voice and other markets.
- The unsponsored cohort.

## 9. Later roadmap (deferred features)

Each item stays deferred until its gate or evidence exists. None of these is scheduled. The overall sequencing is in [08-delivery-roadmap.md](08-delivery-roadmap.md).

| Feature | Why deferred | Gate or evidence that would unlock it |
|---|---|---|
| Statement PDF parsing, then bank digital-signature checks | Manual review is cheaper to build first | Phase 3 Go; the plan's automation path, targeted before about 25 employers (plan v3 §2b, §2e). Signature checks only where banks provide them **[assumption — verify]** |
| Account Aggregator data | Data goes only to regulated entities **[assumption — verify]** | A regulated partner contract and counsel sign-off (plan v3 §2g) |
| P-Provider payouts | Out of MVP | A Go result, an authorised provider, and G-L1 and G-L2 opinions on that route |
| P-Slip operational pilots | Cannot separate employer money from the employee's | Only if G-R fails for P-Bank, priced as operational, with no efficacy claims (plan v3 §2a) |
| Match carry-forward | Keeps employer cost predictable | Founder decision (plan v3 §2b) |
| Public consumer sign-up and free tier | Cost and focus | Employer revenue, retention and cost to serve known (exploration summary §8) |
| Paid consumer tier | Fallback | Match model stopped and retention supports it (plan v3 Phase 3) |
| "Ask my employer" button | Needs a consumer base | Public consumer launch |
| Status tiers (Shuru → Pakka → Surakshit → Azaad) | Out of MVP scope | Proposed (not yet decided): retention data from the pilot shows progress feedback matters |
| Save More Tomorrow pledge, optional goal locks | Not in MVP; locks must never block emergency access | Proposed (not yet decided): counsel review and evidence from pilot behaviour |
| Free-form AI coach | Advice boundary and cost | Proven advice controls and costs (exploration summary §8); counsel sign-off |
| WhatsApp reminders (opt-in only, no AI bot) | Platform bars general AI assistants (plan v3 §2g, S6) | Recheck WhatsApp terms before any use |
| Hindi interface and voice | Scope | Proposed (not yet decided): demand from pilot users |
| Gig-worker payout autopilot | Needs a gig platform and bank partner | A platform sponsor signed the same way as an employer (exploration summary §7) |
| Debt-to-buffer coaching | Sensitive data and advice risk | Counsel opinion on the advice boundary |
| HR and payroll integrations; other markets | Manual is fine at pilot scale; India first | Repeatable demand after Go (exploration summary §7) |

**Permanently off the roadmap:** brand vouchers, adviser referrals, coins with cash value, prize-linked or chance-based rewards, and any commission revenue. Bringing any back would need an explicit founder decision and must fit the covenant (exploration summary §4, §8; plan v3 step 0.1).

# DOC: docs/product/03-user-journeys.md
# 03. User journeys

**Purpose:** walk through every MVP journey for Finance 101 (working name), step by step, for each role, including the edge cases and the failure paths.

**Source:** plan v3 §3 (MVP spec), §2a (flow, timing, award states), §2b (evidence, high-water mark, binding), §2d (data map, payroll files, recovery design), §2f (eligibility, arms, windows, stopping rules). UX principles come from exploration-summary §1 and §8 and exploration-product §3. Plan v3 wins on any conflict.

Related documents: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

## Ground rules for every journey

- **We never hold money.** Employees move their own money in their own UPI app; the employer pays awards by bulk transfer (P-Bank). See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).
- **We never see or ask for a PIN, OTP or password,** and we never call.
- **The coach is scripted:** reviewed flows with fixed buttons. No vouchers, referrals, commissions or product picks.
- **Roles:** Employee; Programme owner (HR); Payroll approver; Ops reviewer; Support.
- **Route:** P-Bank for every efficacy pilot. P-Slip (operational pilots only) and P-Provider (out of MVP) are not drawn here.

---

## 1. Employee onboarding: invite to first save

**Goal:** an invited employee goes from the HR invite to a first save in one sitting. Following the exploration finding, the first save is the last onboarding step.

### Steps

| # | Screen | What the employee does | What the system does |
|---|---|---|---|
| 1 | Invite landing | Opens the employer link from the HR invite and enters (or auto-receives) the employer code | Resolves the employer, its rule version and its enrolment window. Refuses the code outside the 14-day window |
| 2 | Phone login | Enters a phone number; the login code auto-fills | Sends the code by SMS (the only SMS use). Starts device binding |
| 3 | Age and work email | Confirms 18+; enters work email and employee ID | Sends a check to the work email. Records the employee ID for payroll matching |
| 4 | Experience self-attestation | Confirms total full-time experience is 3 years or less | Stores the attestation. Current-employer tenure is HR-verified, not asked here |
| 5 | Layered notice | Reads a short summary; can expand each layer | Shows counsel-approved text (G-L3) |
| 6 | Four consents | Ticks each one separately: terms, sponsorship sharing, research, notifications | Records each consent with its version and time. Notifications can be declined without blocking enrolment; the other three are needed to join the pilot |
| 7 | What your employer sees and never sees | Reads it and taps Continue | See the copy below. This screen comes before any enrolment step |
| 8 | Emergency Fund jar | Keeps or renames the jar; picks essential costs from presets; sees 1-month and 3-month targets; picks payday and a plan amount from presets | Targets are worked out on the device. No photo, no proposed amount from salary (an amber item in the SEBI matrix) |
| 9 | Nominate account | Enters a savings account in their own name that is not the salary account | Name match against the profile name. One participant per account (keyed hash of account number and IFSC). Builds the UPI destination from the verified account details where the user's UPI app supports account number and IFSC **[assumption — verify]**. A VPA is accepted only through the binding method that passes G-V |
| 10 | Baseline statement | Downloads a bank-generated PDF statement and uploads it | Strips metadata. Queues it for Ops review: masked account number matches, holder name, date range, closing balance and transactions. Single-line crops are rejected |
| 11 | Waiting for check | Sees "We're checking your statement" | Ops reviewer accepts or rejects (see journey 6). On acceptance, H_0 is set to the baseline adjusted balance AB |
| 12 | Randomisation reveal | Opens the app after a "Your plan is ready" notification | The concealed allocation service reveals arm A, B or C. The reveal is logged |
| 13 | Plan screen for the arm | Reads what their plan includes | Arm-specific copy (see the screen inventory) |
| 14 | First save | Taps [Move ₹X] and completes the transfer in their UPI app (Android) or copies details (iOS), then marks [Done] | Records the self-report. Only statement evidence counts towards awards |

### "What your employer sees and never sees" (copy direction)

- **Your employer sees:** that you are enrolled (payroll and benefits staff only, with your consent); the award amounts it pays you; and totals for groups of at least 25 people.
- **Your employer never sees:** your balance, your transactions, your withdrawals, your debts or how you use the app.
- **Plain disclosure:** payroll may be able to work out which group you are in from the award lines. The research consent says this too.
- **Your account is yours.** It continues free if you leave your employer.

### Onboarding flow

```mermaid
flowchart TD
    Invite["Open HR invite link and employer code"] --> Window{"Inside 14-day enrolment window?"}
    Window -->|"No"| Closed["Enrolment closed message"]
    Window -->|"Yes"| Login["Phone login with auto-filled code"]
    Login --> Age{"18+ and work email verified?"}
    Age -->|"No"| Decline["Polite decline and consumer waiting list"]
    Age -->|"Yes"| Exp{"Self-attested experience 3 years or less?"}
    Exp -->|"No"| Decline
    Exp -->|"Yes"| Notice["Layered notice"]
    Notice --> Consents["Four separate consents"]
    Consents --> Req{"Terms, sharing and research consents given?"}
    Req -->|"No"| Exit["Cannot join the pilot - explain and offer waiting list"]
    Req -->|"Yes"| Sees["What your employer sees and never sees"]
    Sees --> Jar["Set up Emergency Fund jar"]
    Jar --> Nominate["Nominate own savings account (not salary)"]
    Nominate --> Match{"Name match and account not already used?"}
    Match -->|"No"| Fix["Explain and retry with another account"]
    Fix --> Nominate
    Match -->|"Yes"| Baseline["Upload baseline bank statement"]
    Baseline --> Review{"Ops review accepts?"}
    Review -->|"No"| Reupload["Reason shown and re-upload"]
    Reupload --> Baseline
    Review -->|"Yes"| Reveal["Randomisation reveal (A, B or C)"]
    Reveal --> Plan["Plan screen for the arm"]
    Plan --> First["First save via UPI"]
```

### Edge cases and failure paths

- **Ineligible invitee** (under 18, failed work-email check, experience over 3 years): a polite decline that never says "you failed", plus the waiting list for a later consumer launch. No free app in the MVP.
- **No second savings account:** can't join the research pilot. The app says so without naming any bank. The share excluded is measured and reported (§2f).
- **Name mismatch:** the employee sees what didn't match and can retry. *Proposed (not yet decided):* a reviewer-assisted fallback using the statement's holder name.
- **Account already nominated by someone else:** rejected without saying whose; repeats are flagged for Ops.
- **Baseline statement rejected:** the reason is shown with a one-line fix. If the window closes before acceptance, the employee is not randomised.
- **First save fails or is skipped:** onboarding still completes, with no guilt copy.

---

## 2. Employee: the monthly payday loop

**Goal:** a few-second habit on payday, then one statement upload a week later.

### Steps

1. **Payday nudge (P_k).** A local notification fires on the payday. The lock screen shows "It's payday" and no amount or name.
2. **Nudge sheet.** The app shows three buttons: [Move ₹X] (the plan amount), [Half] and [Skip]. Skip is a normal choice and gets a neutral reply.
3. **Hand-off.**
   - **Android:** the app opens the user's UPI app with the destination built from the verified account details and the amount filled in. The employee approves with their UPI PIN inside the UPI app. We never see it.
   - **iOS:** the app shows the account details and the amount to copy, and the employee pays from their UPI or bank app.
4. **Return.** Back in the app, the employee taps [Done], [It failed] or [Later].
   - **Done:** a short acknowledgement and the streak updates. This is a self-report, not evidence.
   - **It failed:** the scripted help says the bank and UPI app own the failure, suggests trying again later, and never asks for a PIN or OTP.
   - **Later:** one follow-up reminder inside the weekly limit and outside quiet hours.
5. **Cutoff (T_k = P_k + 7).** The balance at T_k is the one that counts. *Proposed (not yet decided):* a reminder on T_k + 1 asking for the statement.
6. **Cycle statement upload (due T_k + 5).** A guided upload of a bank-generated statement covering T_k. Metadata is stripped. At T_3 the app asks for one statement running from the baseline to T_3.
7. **Review and award (by T_k + 10).** Ops reviews it. The ledger computes G_k = AB at T_k − H_{k−1}; Match_k = min(₹500, 50% × max(0, G_k)); H_k = max(H_{k−1}, AB at T_k).
8. **Award shown.** Arms B and C see the gross award and the expected pay date: "₹X from your employer, before tax". An expected net figure appears only if payroll supplies an authoritative calculation. Otherwise: "Tax is deducted as your payroll applies it". Arm A sees that the statement was accepted and their progress; their ₹1,000 participation payment appears after T_3.
9. **Paid (P_{k+1}).** The award arrives in the nominated account with the programme narration. The app shows "Paid" once the bank confirms (state `credited`). That credit is excluded from AB, so the employer's money never counts as the employee's saving.

### Award states in user language

The ledger states are exactly those in plan v3 §2a. The wording below is *Proposed (not yet decided)*; counsel signs off final copy.

| Ledger state | What the employee sees |
|---|---|
| `computed` | "Working out your award" |
| `held` | "On hold: we need to check something" plus the reason in plain words (evidence flag, leaver check or account-change hold) |
| `awarded` | "₹X from your employer, before tax. Expected on [date]" |
| `in_file`, `approved`, `payslip_recorded`, `transfer_initiated`, `pending` | "With your payroll team" |
| `failed_retry_due` | "The transfer didn't go through. Your payroll will try again in the next run. You still get it" |
| `alt_account_required` | "We need another account in your name to pay you. The amount is still owed to you" |
| `credited` | "Paid" |
| `paid_in_final_settlement` | "Paid with your final settlement" |
| `rejected` | "Payroll sent this back. We're fixing it" |
| `superseded` | Hidden; the corrected line is shown |
| `lapsed` | Shown only if G-L2 allows lapse for that award type, with the reason |
| `recovered` | "An overpayment was recovered", with the amount and date |

### Payday loop sequence

```mermaid
sequenceDiagram
    participant E as Employee
    participant A as App
    participant U as UPI app
    participant B as Bank
    participant S as Our backend
    participant P as Payroll
    A->>E: Local notification - It's payday (no amount)
    E->>A: Taps Move plan amount, Half or Skip
    alt Android
        A->>U: Opens UPI intent to verified account with amount
        E->>U: Approves with UPI PIN (never seen by us)
        U->>B: Transfer to nominated savings account
        U-->>A: Returns to app
    else iOS
        A->>E: Shows account details and amount to copy
        E->>U: Pays manually in UPI or bank app
        U->>B: Transfer to nominated savings account
    end
    E->>A: Marks Done, It failed or Later
    A->>S: Self-report recorded (not evidence)
    Note over E,S: Cutoff T_k is payday plus 7 days
    E->>B: Downloads statement covering T_k
    E->>A: Uploads statement by T_k plus 5
    A->>S: Statement with metadata stripped
    S->>S: Ops review, then high-water award calculation
    S-->>A: Award shown as gross amount with tax caveat
    S->>P: Award lines in monthly file via portal
    P->>B: Bulk transfer with programme narration on P_k+1
    B-->>E: Credit lands in nominated account
    P->>S: Status file upload
    S->>S: Reconcile and mark credited
    S-->>A: Award shown as Paid
```

### Edge cases and failure paths

- **Late evidence:** accepted until T_{k+1}, paid a cycle later and flagged. If T_k can't be read, cycle k earns nothing and growth is measured at the next cutoff. T_3 evidence is accepted until T_3 + 14, then counts as missing.
- **Lump sum above the cap:** only ₹500 is matched; nothing carries forward.
- **Payout returned:** `failed_retry_due`, one retry next run; Credits_t falls when the return posts, so AB is unchanged. A second failure moves to `alt_account_required`.
- **File misses the cut-off:** rolls to the next run; the award stays dated to cycle k and the app updates the date.
- **Evidence flagged:** the line is `held`; the employee is asked for a fresh statement, never accused.
- **Several skipped months:** no loss alerts; one flex month every six months.

---

## 3. Employee: life events

### 3a. Withdrawal and rebuild

1. The employee takes money out of the fund. The app learns this only from the next statement; we never question it.
2. The app replies: "This is what it's for."
3. The progress screen explains the high-water mark in plain words. *Proposed copy:* "Your employer matches new growth. Your fund's highest point so far is ₹X. When you put money back, it rebuilds your fund, but the match starts again once you pass ₹X. Nothing you've already earned is taken back."
4. Withdrawals never reverse an earned award and never lower the high-water mark H. Money withdrawn and put back can't earn twice.

Worked example (arm B, from plan v3 §2b): the employee saves ₹500 by T_1 (match ₹250, H ₹500), withdraws ₹500 by T_2 (no match, H stays ₹500), puts ₹500 back by T_3 (no match, because the fund only returned to ₹500). Saving any more above ₹500 earns a match again.

The research outcome (AB at T_3 minus baseline AB) is separate and doesn't use H. See [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

### 3b. Changing the nominated account

1. **Settings → Change account.** The employee enters the new account, which must be in their own name and not the salary account.
2. **Re-verification:** name match, destination binding as at onboarding, and a baseline statement for the new account (B_new).
3. **7-day hold.** The change takes effect only after 7 days. The old device and the registered email are told straight away, so a hijacker can't change the account quietly.
4. **Statement from the old account** up to the change date. If it is supplied and the transfer from old to new appears on the new statement, AB carries over (the old account's AB is frozen and added). If either is missing, the new account starts fresh: H_new equals AB_new at verification.
5. **Payroll tasks.** The Payroll approver gets a task to add the new beneficiary (journey 5) and to deactivate the old one within 30 days, and to confirm both.
6. Awards in the pipeline during the hold stay `held` with the reason "account-change hold". *Proposed (not yet decided):* lines already `approved` or later continue to the old verified account.

### 3c. Lost device or new number

- **Lost device, same number:** log in on the new device with a login code. The app is read-only for 72 hours. The account and VPA can't change for 7 days. The old device and the registered email are told. Payouts keep going to the account already verified.
- **New number, old device still available:** request the change from the old device.
- **New number, old device gone:** use the web recovery form. It needs a code sent to the registered email and a fresh bank statement showing the holder name. An Ops reviewer works it from the scripted checklist (journey 6). The old number is told. Recovery is never done by phone.

```mermaid
sequenceDiagram
    participant E as Employee
    participant N as New device or web form
    participant S as Our backend
    participant O as Old device and email
    participant R as Ops reviewer
    alt Same number
        E->>N: Logs in with login code
        N->>S: Bind new device
        S->>O: Notice of new device login
        S-->>N: Read-only for 72 hours
        S->>S: Block account and VPA changes for 7 days
    else New number without old device
        E->>N: Opens web recovery form
        S->>O: Code sent to registered email
        E->>N: Enters email code and uploads fresh statement
        N->>S: Recovery request queued
        S->>R: Checklist task
        R->>S: Checks holder name and statement, logs each step
        alt Checks pass
            S->>O: Notice sent to old number
            S-->>N: New number bound, read-only and change limits apply
        else Checks fail
            S-->>N: Recovery refused with reason and next step
        end
    end
    Note over S: Payouts continue to the already verified account
```

### 3d. Leaving the employer

1. Payroll or HR records the leaver (a manual update in Phase 2) with the last working day.
2. Awards already earned, and any participation payment due, are paid in final settlement (state `paid_in_final_settlement`). Lines under review are `held` with the reason "leaver check".
3. No new awards for cycles that close after the last working day.
4. The app tells the employee what is owed, by whom, and when.
5. The account continues free. The employer link is removed 90 days later. Research participants keep what they've earned.

### 3e. Downloading or deleting data

1. **Settings → Data download** gives the employee their own data. *Proposed (not yet decided):* delivered in-app, never by email attachment.
2. **Settings → Delete my account.** The app shows what is deleted, what is kept and why: ledger values and keyed hashes needed for payroll and legal records, audit logs (kept at least 1 year as personal data), and pseudonymised research data under the ethics approval.
3. Account data is erased within 30 days. Evidence images follow the retention rule. Backups age out within 35 days, and any restore replays the deletion log.
4. **Consent withdrawal** is separate per consent. Withdrawing research consent ends research use but not the coaching account.

*Proposed (not yet decided):* if award lines are still outstanding, the app explains that the employer still owes them, and a beneficiary-deactivation task is raised at once.

### 3f. Disputes

The employee raises a dispute in the app. It is answered within 5 business days. We own the calculation, payroll owns payment execution, and the banks own UPI failures. The answer says plainly which party is responsible.

---

## 4. Programme owner (HR): contract to reports

1. **Contract.** Order form with the plan-rule version, eligible headcount by pay band, invitation commitment (at least 400 per employer), randomisation, secured budgets for match, starter, participation payments and on-cost, and payroll dry-run terms. Contracts are manual in Phase 2. See [01-product-overview.md](01-product-overview.md).
2. **Portal set-up.** Programme owner and Payroll approver accounts, each with MFA. The two roles see different things.
3. **Payroll dry run** with fake data before enrolment (journey 5).
4. **Invite campaign.** During the 14-day enrolment window (starting the day after a payday), HR sends our generic invite to tenure-eligible staff. Sponsorship stays voluntary and outside management processes. *Proposed (not yet decided):* HR applies the tenure filter and sends one employer link and code; we never receive a staff list.
5. **Aggregate reports** (PDF in Phase 2): totals only, minimum cell size 25, enforced in code; pay-band results pooled across employers. Views and exports are logged, and each employer gets a monthly report of its own access.
6. **HR never gets** individual balances, transactions, withdrawals, app usage or arm labels.

**Failure paths:** a manager asking for individual data is refused under the contract and portal roles; 2 or more credible reports of pressure to enrol pause enrolment or matches; low enrolment activates the reserve fourth employer.

---

## 5. Payroll approver: beneficiaries, files and reconciliation

### 5a. Beneficiary set-up and deactivation

1. The portal raises a set-up task for each enrolled participant. *Proposed (not yet decided):* tasks are raised for every randomised participant in all arms, so set-up doesn't reveal the arm, and early enough for arm C's starter in the first payroll after enrolment.
2. The approver opens a one-time link (never email) showing name, account number, IFSC and employee ID.
3. The approver adds the beneficiary in the employer's bank portal and confirms in our portal.
4. **Deactivation:** within 30 days of programme exit or an account change, the approver deactivates the old beneficiary and confirms. Overdue tasks escalate. *Proposed (not yet decided):* escalation goes to the Programme owner and the contract contact.

### 5b. Monthly file, status and reconciliation

1. After review and award (by T_k + 10), the portal shows the file is ready.
2. The approver generates the file on demand. The link lasts 48 hours, works once per approver and is watermarked. The file carries employee ID, name, cycle, award type, gross amount and beneficiary reference. It carries no account numbers.
3. Before approving, the approver confirms the previous file was deleted.
4. The approver approves before cut-off C_{k+1}. Lines move to `approved`. Lines rejected for a reason move to `rejected` and get a corrected line.
5. Payroll records the gross line on the payslip for TDS (per G-L2) and pays by bulk transfer with the programme narration on P_{k+1}.
6. The approver uploads the bank status file by P_{k+1} + 3 business days. We parse it and delete it.
7. Reconciliation runs. Any gap blocks the next file until resolved.

```mermaid
flowchart TD
    Ready["File ready after review by T_k plus 10"] --> Gen["Approver generates file (48h, one-time, watermarked)"]
    Gen --> Prev{"Previous file deletion confirmed?"}
    Prev -->|"No"| ConfirmDel["Confirm deletion first"]
    ConfirmDel --> Prev
    Prev -->|"Yes"| Check["Check lines against payroll"]
    Check --> Reject{"Any line to reject?"}
    Reject -->|"Yes"| Rej["Mark rejected with reason - corrected line follows"]
    Reject -->|"No"| Cut{"Before payroll cut-off C_k+1?"}
    Rej --> Cut
    Cut -->|"No"| Roll["Rolls to next run (paid P_k+2)"]
    Cut -->|"Yes"| Approve["Approve file"]
    Approve --> Pay["Payslip line recorded and bulk transfer with narration"]
    Pay --> Status["Upload bank status file by P_k+1 plus 3 business days"]
    Status --> Recon{"Reconciliation invariants hold?"}
    Recon -->|"Yes"| Done["Lines credited and next file unblocked"]
    Recon -->|"No"| Block["Exception raised - next file blocked"]
    Block --> Resolve["Ops and payroll resolve the gap"]
    Resolve --> Recon
```

### 5c. Reconciliation exceptions

| Exception | What happens |
|---|---|
| First failure or return | `failed_retry_due`; one retry in the next run |
| Second failure | `alt_account_required`; the employee verifies another account in their own name; the amount stays owed |
| Bank hasn't confirmed | Stays `pending`; chased at the status deadline |
| File total doesn't match line totals | Next file blocked until fixed |
| Overpayment | `recovered` only as G-L2 allows; a correction posts a negative entry and a new line, never an edit |
| Employer misses a payment | Escalated under the contract; participants are told plainly what is owed and by whom |

More than 2% of award lines wrong in a cycle triggers a pause (stopping rule). See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) for the invariants.

---

## 6. Ops reviewer and Support

### 6a. Evidence review queue

1. The reviewer opens the next item. The viewer is no-download and watermarked, and masks counterparties where the format allows. Arm labels are hidden (blinding is partial under P-Bank).
2. Global duplicate detection has already run: file hashes, image fingerprints, keyed hashes of transaction references.
3. Checks: masked account number, holder name, date range covering the cutoff, closing balance and transactions; no crops.
4. The reviewer records the T_k balance and employer credits with the programme narration. The ledger computes AB, G_k and the award.
5. **Accept, reject with a reason code, or flag.** A second reviewer checks flags. Seeded items with known answers enter monthly in Phase 2. Every action is audit-logged; alerts fire on queue age.

### 6b. Recovery checklist (scripted, never by phone)

1. Confirm the email code was entered.
2. Check the fresh statement: holder name matches the profile and the nominated account.
3. Check duplicate and fraud signals.
4. Approve or refuse; log each step.
5. Confirm the old number was notified and the read-only and change limits are applied.
6. The recovery statement is deleted 30 days after the case closes.

### 6c. Support

- In-app only; disputes answered within 5 business days with the responsible party named.
- Off-script money questions get the fixed answer: "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees."
- Reports of pressure to enrol, or of borrowing in order to save, go to the safety review (stopping rules).
- Ticket text is kept 1 year after closure; evidence images never go into tickets.

---

## Screen inventory

| Screen | Purpose | Arm differences |
|---|---|---|
| Invite landing | Resolve employer and window | None |
| Phone login | Login code, device binding | None |
| Age and work email | 18+ and employment check | None |
| Experience self-attestation | Segment filter | None |
| Decline and waiting list | Polite exit for ineligible invitees | Not randomised |
| Layered notice and four consents | Separate, versioned consents | None (randomisation explained in research consent) |
| What your employer sees | Privacy wall, before enrolment | None |
| Emergency Fund jar | Name, costs, 1- and 3-month targets, payday and plan amount | None |
| Nominate account | Own non-salary account, name match, binding | None |
| Baseline statement | Evidence for H_0 and research baseline | None (before randomisation) |
| Randomisation reveal | Show assignment after baseline accepted | A, B or C |
| Plan screen | What the plan includes | A: reminders plus ₹1,000 participation payment after T_3. B: 50% match on growth above the previous high, up to ₹500 a cycle. C: as B plus a ₹500 starter in the first payroll |
| Home and progress | Fund growth, milestones, monthly streak | B and C also show awards and their states. A shows the participation payment date |
| Payday nudge sheet | [Move ₹X] [Half] [Skip] | None |
| UPI hand-off / copy details | Android intent or iOS copy | None |
| Return result | [Done] [It failed] [Later] | None |
| Cycle statement upload | Evidence for T_k | None |
| Award detail | Gross amount, date, state, tax caveat | B and C only (A sees its payment after T_3; C also sees the starter) |
| Withdrawal reply and high-water explainer | "This is what it's for" | Explainer copy for B and C. *Proposed:* A gets the reply without match wording |
| Lessons | 8–12 reviewed 2-minute lessons, English and Hinglish | None |
| Coach | Scripted flows, fixed buttons | None |
| Settings | Notifications, language, consents, download, deletion, support, recovery, account change | None |
| Recovery web form | New-number recovery | None |
| Dispute and support | In-app tickets | None |
| Portal (two roles, MFA) | Programme owner: suppressed totals. Payroll approver: beneficiaries, files, status | Award lines can reveal arm to payroll (disclosed) |
| Ops console | Review queue, ledger, eligibility, support lookup, recovery checklist | Arm labels hidden from reviewers |

## UX and copy principles

- **No loss alerts, guilt or nagging.** Skip is a normal button. Copy is checked against the 2023 dark-patterns guidelines **[assumption — verify]** at G-L1.
- **A few seconds a month:** one payday tap, one statement upload.
- **Lock-screen privacy:** no amounts or names in notifications; push and email text stay generic.
- **At most 3 nudges a week, with quiet hours.** *Proposed (not yet decided):* 10pm to 8am, from the exploration.
- **Monthly streak** with one flex month every six months; no daily streaks.
- **Never ask for an OTP, PIN or password,** and never call. Repeated on recovery and support screens.
- **Gross, not net,** unless payroll supplies the net figure.
- **Coach tone:** a calm older sibling; one idea and one button per message; lakh and crore; English or Hinglish.
- **Education, not advice:** never name a bank, fund or scheme.
- **Say who owes what:** us for calculation, payroll for payment, the bank for UPI.

## Conflicts and gaps found in the sources

1. **Payday:** §3 lets the user pick payday; §2a fixes P_k per employer. *Proposed:* the user shifts only the reminder day.
2. **Per-person tenure check** is not specified (see journey 4).
3. **Beneficiary set-up timing** versus arm C's first-payroll starter is not specified.
4. **Deletion with outstanding awards** is not specified (see 3e).
5. **Quiet-hours times** come from the exploration, not plan v3.
6. Exploration-product §3's LLM coach and adviser partner are superseded by plan v3's scripted coach with no referrals.

# DOC: docs/product/04-architecture.md
# 04. Architecture

Purpose: describe how Finance 101 (working name) is built: its structure, modules, data, interfaces, jobs, environments and the decisions behind them.

Source: plan v3 §4 (architecture outline), §2a (money flow, routes and states), §2b (verification and reward basis), §2d (procurement pack: data-flow map, audit log, backups), §3 (MVP spec), §1 (Phase 1 work breakdown); exploration summary §6 and §8.

Related documents: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

**How to read this document.** Plan v3 §4 is an outline. It fixes the shape (a cross-platform app, a modular monolith, managed PostgreSQL, encrypted object storage, a separate research schema, write-once audit storage, a server-rendered employer portal, managed containers in an Indian cloud region) and the security baseline. Everything more detailed than that, such as entity fields, endpoint paths, job schedules and service names, is marked **Proposed (not yet decided)**. The named Phase 1 team will confirm or replace those proposals in its person-loaded estimate (plan v3 §1, G0 condition 5). No vendor or cloud provider has been chosen.

---

## 1. Architecture principles

These principles come straight from plan v3 and the exploration summary. They constrain every later choice.

1. **We never hold money.** Employer money never enters our accounts, and we never see a UPI PIN or OTP (plan v3 §2a). The employee moves their own money in their own UPI app. The employer pays awards by bulk bank transfer from its own bank (route P-Bank). Our system computes, records and reports; it does not move funds. G-L1 must confirm whether any route needs RBI authorisation **[assumption — verify]**.
2. **A privacy wall between employer and employee data.** Employers learn who is enrolled and the award amounts, because payroll needs them, and only payroll and benefits staff see that, with recorded consent. Employers never see balances, transactions, withdrawals or app usage. Reports are totals with a minimum cell size of 25, enforced in code (plan v3 §2d, §2f; exploration summary §7). The wall is a property of the architecture, not only of the contract: the portal has no query path that returns an individual's balance.
3. **India region for everything we store.** Our backend, object store, research store, audit store and backups live in India. Where the data-flow map says "India", that is a requirement each vendor's DPA must confirm in Phase 0 (plan v3 §2d).
4. **A modular monolith.** One deployable backend, split into modules with clear internal boundaries. This suits a team of three engineers and a 10-week build (plan v3 §1, §4) and keeps transactions simple for the ledger.
5. **Append-only, signed money records.** Award lines are in exactly one state at a time; ledger entries are append-only and signed; a correction never edits a line (plan v3 §2a). Detail is in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).
6. **Scripted, deterministic coach.** No free-form AI in the MVP, and no free text reaches any model (plan v3 §2c, §3). The coach is a set of reviewed flows with fixed buttons, served from a locked copy library.
7. **Minimum data, pseudonymous telemetry.** Logs and metrics use pseudonymous IDs and never contain amounts (plan v3 §4). Pseudonymous records are still treated as personal data (plan v3 §2d).
8. **Manual first, automate later.** Evidence review, employer admin, reconciliation follow-up and reports are manual or semi-manual in Phase 2 (plan v3 §3). The design leaves room for PDF parsing and Account Aggregator data later (plan v3 §2b automation path), without building them now.

---

## 2. System context

The system context shows Finance 101 and the people and systems it touches. Note what is absent: no arrow carries money through Finance 101.

```mermaid
flowchart LR
    EMP["Employee (participant)"]
    HR["Programme owner (employer HR)"]
    PAY["Payroll approver (employer payroll and finance)"]
    OPS["Ops reviewer and Support (our staff)"]
    F101["Finance 101 platform"]
    UPI["Employee's UPI app"]
    BANK["Employee's banks (salary and nominated savings account)"]
    EBANK["Employer bank portal"]
    PAYROLL["Employer payroll system"]
    SMS["SMS gateway (login codes only)"]
    PUSH["Push services (Google and Apple)"]
    MAIL["Email vendor"]
    STORES["App stores"]
    VAPT["VAPT firm"]
    STEW["Data steward (holds research linking key)"]
    STAT["Statistician"]

    EMP -->|"enrols, nominates account, uploads statements"| F101
    F101 -->|"payday nudge, progress, awards shown gross"| EMP
    EMP -->|"moves own money"| UPI
    UPI -->|"transfer to nominated account"| BANK
    BANK -->|"bank-generated statement PDF"| EMP
    HR -->|"views suppressed totals"| F101
    PAY -->|"downloads match file, uploads status"| F101
    PAY -->|"sets up beneficiary, approves run"| EBANK
    PAYROLL -->|"payslip line for TDS"| PAY
    EBANK -->|"bulk transfer with programme narration"| BANK
    F101 -->|"login codes"| SMS
    F101 -->|"generic notifications"| PUSH
    F101 -->|"emails without amounts"| MAIL
    STORES -->|"distribute app"| EMP
    VAPT -->|"tests release candidate"| F101
    F101 -->|"pseudonymised research data"| STEW
    STAT -->|"allocation sequence"| F101
    OPS -->|"review evidence, recovery, support"| F101
```

**Actors.** The five roles in plan v3 terms:

| Role | Who | What they do in the system |
|---|---|---|
| Employee | The participant, 18+, invited by their employer | Uses the mobile app: sign-up, consents, nomination, statements, nudges, progress, lessons, settings |
| Programme owner (HR) | Employer HR or benefits lead | Uses the employer portal to see suppressed totals; never sees individuals |
| Payroll approver | Employer payroll or finance | Uses the employer portal to handle beneficiary set-up and deactivation tasks, download match files, approve, upload status |
| Ops reviewer | Our trained staff, two named reviewers | Uses the ops console: verification queue, ledger and state view, eligibility, recovery checklist |
| Support | Our trained staff | Uses the ops console for support lookup; in-app tickets only, never by phone |

**External systems.** UPI apps and banks are outside our control (Android intent and iOS hand-off; see §5.2). The employer's bank portal holds the participant's account number and IFSC from beneficiary set-up onwards, which is why the deactivation duty exists (plan v3 §2d). SMS is used only for login codes, and push and email carry generic text with no amounts or names. The VAPT firm tests the frozen release candidate (plan v3 §1). The data steward holds the research linking key, so the research store cannot be relinked by our product team. The statistician generates the allocation sequence before enrolment (plan v3 §2f). Who acts as data steward is **not yet decided**.

---

## 3. Container view

Containers are separately runnable or separately stored pieces. The backend is one deployable, but it is shown with its three front doors.

```mermaid
flowchart TB
    subgraph CLIENTS["Clients"]
        APP["Mobile app (React Native or Flutter, native UPI module)"]
        PORTAL["Employer portal (server-rendered, MFA)"]
        CONSOLE["Ops console (server-rendered, MFA, access-logged)"]
    end

    subgraph BACKEND["Backend: modular monolith, managed containers, India region"]
        API["Public API for the app"]
        WEB["Portal and console web tier"]
        CORE["Domain modules"]
        JOBS["Job scheduler and workers"]
    end

    subgraph DATA["Data stores, India region"]
        PG[("Managed PostgreSQL: operational schema and ledger")]
        OBJ[("Encrypted object store: evidence, recovery forms")]
        TEST[("Separate tester bucket")]
        RES[("Research store: separate schema, pseudonymised")]
        AUD[("Write-once audit store")]
        KMS["KMS: field keys, hash keys, ledger signing keys"]
        BAK[("Backups, 35 days, separate keys")]
    end

    subgraph EXT["External services"]
        SMS["SMS gateway"]
        PUSH["Push services"]
        MAIL["Email vendor"]
        CRASH["Crash reporting"]
        DESK["Helpdesk"]
    end

    APP -->|"TLS, device-bound session"| API
    PORTAL --> WEB
    CONSOLE --> WEB
    API --> CORE
    WEB --> CORE
    JOBS --> CORE
    CORE --> PG
    CORE --> OBJ
    CORE --> RES
    CORE --> AUD
    CORE --> KMS
    PG --> BAK
    OBJ --> BAK
    CORE --> SMS
    CORE --> PUSH
    CORE --> MAIL
    APP --> CRASH
    CORE --> DESK
```

| Container | Responsibility | Plan v3 basis |
|---|---|---|
| Mobile app | All employee flows in §3: sign-up, consents, jar, nomination, statement upload, payday nudge, UPI hand-off, progress, lessons, settings. Local notifications for payday. On-device target arithmetic | §3, §4 |
| Employer portal | Two roles (payroll approver, programme owner), MFA, suppressed totals, beneficiary tasks, file download and status upload | §3, §2d |
| Ops console | Verification queue, ledger and state view, eligibility, support lookup, recovery checklist; no-download evidence viewer | §3, §2d |
| Backend | Modular monolith in whichever language the team knows best | §4 |
| PostgreSQL | Operational data, unique keys on award lines, append-only signed ledger | §4 |
| Object store | Evidence and recovery forms with per-object encryption and lifecycle deletion | §2d, §4 |
| Tester bucket | G-V statements and harness logs, deleted 30 days after the G-V report | §2d |
| Research store | Separate schema, pseudonymised, no row-level download; linking key held by the data steward | §2d, §4 |
| Audit store | Write-once, India, separate keys, at least 1 year | §2d |
| KMS | Field-encryption keys, keyed-hash keys for dedupe, signing keys | §2d, §4 |
| Backups | Everything in our stores, 35 days, separate keys | §2d |

**Gap noted.** Plan v3 §4 calls research data "a separate research schema", while §2d calls it a "separate store". This document treats it as a separate schema with its own credentials and no row-level export, which satisfies both readings. Whether it should be a physically separate database is **Proposed (not yet decided)**; privacy counsel's G-L3 view should settle it.

---

## 4. Backend modules

The backend is split into nine modules. Each owns its tables; other modules call it through an internal interface, never by reading its tables directly. This keeps a later split possible and makes the privacy wall checkable.

```mermaid
flowchart TB
    subgraph MONO["Backend modular monolith"]
        IDN["Identity and consents"]
        NOM["Nomination and binding"]
        EVD["Evidence"]
        LED["Ledger and high-water engine"]
        RND["Randomisation"]
        PRF["Payroll files"]
        RPT["Reporting with suppression"]
        NTF["Notifications and coach content"]
        AUDM["Audit"]
    end

    APIG["App API"] --> IDN
    APIG --> NOM
    APIG --> EVD
    APIG --> NTF
    WEBG["Portal and console"] --> EVD
    WEBG --> LED
    WEBG --> PRF
    WEBG --> RPT
    IDN --> NOM
    NOM --> EVD
    EVD --> RND
    EVD --> LED
    RND --> LED
    LED --> PRF
    PRF --> LED
    LED --> RPT
    IDN --> AUDM
    NOM --> AUDM
    EVD --> AUDM
    LED --> AUDM
    RND --> AUDM
    PRF --> AUDM
    RPT --> AUDM
```

### 4.1 Identity and consents

- Phone login with an auto-filled login code; 18+ check; work-email check; employer link and code; experience self-attestation (plan v3 §3).
- Four separate consents (terms, sponsorship sharing, research, notifications), each versioned, timestamped and withdrawable.
- Device binding and the recovery state machine: read-only for 72 hours on a new device, 7-day lock on account and VPA changes (plan v3 §2d). See [05-security-privacy.md](05-security-privacy.md).
- Staff and employer users with MFA and roles.
- Leaver handling: the employer link is removed 90 days after the last working day; the account continues free (plan v3 §2a).

### 4.2 Nomination and binding

- One nominated savings account per participant, in their own name, not the salary account, checked by name match (plan v3 §2a, §3).
- One participant per account, enforced by a keyed hash of account number and IFSC (plan v3 §2b).
- Destination binding: build the UPI destination from verified account and IFSC details where the user's UPI app supports it; accept a VPA only if the G-V harness approves a binding method (plan v3 §2b) **[assumption — verify]**.
- Account change: restarts verification and starts a 7-day hold; creates beneficiary deactivation and set-up tasks for the employer.
- Beneficiary task tracking for P-Bank: set-up through a one-time link, never email; employer confirms; deactivation within 30 days of programme exit or account change, with confirmation (plan v3 §2d).

### 4.3 Evidence

- Guided statement upload with metadata stripped; storage in the encrypted object store.
- Review queue for Ops reviewers, blind to arm labels; second reviewer for flagged items; monthly seeded submissions in Phase 2 (plan v3 §2b).
- Global duplicate detection: file hashes, image fingerprints, keyed hashes of transaction references.
- Extracted values only: closing balance at the cutoff, identified employer credits, date range, masked account match. Counterparty names are never extracted, and the viewer masks them where the format allows.
- Retention: images kept until 90 days after the cycle's payment or the research data lock, whichever is later; extracted values and keyed hashes stay with the ledger (plan v3 §2b).
- No OCR or statement parsing in the MVP; extraction is manual entry by the reviewer (plan v3 §3).

### 4.4 Ledger and high-water engine

- Computes AB (adjusted balance) and the high-water mark H per participant and cycle, then G_k, Match_k = min(cap, 50% × max(0, G_k)), and H_k = max(H_{k−1}, AB at T_k) (plan v3 §2b).
- Handles late evidence, employer-credit reversals, tax withholding and account change exactly as in the plan's worked examples.
- Owns award lines (match, starter, participation payment) and their current-state model, the append-only signed ledger entries, and the reconciliation invariants. Any gap blocks the next file (plan v3 §2a).
- The full state machine, invariants and worked examples live in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

### 4.5 Randomisation

- Holds the statistician's pre-generated permuted blocks of 5 and 10 within each stratum (employer by four take-home pay bands), A:B:C = 2:2:1 (plan v3 §2f).
- Concealed allocation: the assignment is revealed only after baseline evidence is accepted, and every reveal is logged.
- No staff role can read unrevealed allocations. Detail of the design is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

### 4.6 Payroll files

- Generates the monthly match file on demand: employee ID, name, cycle, award type, gross amount, beneficiary reference. No account numbers in monthly files under P-Bank (plan v3 §2d).
- One-time, watermarked download link, valid 48 hours, once per approver. Never sent by email.
- Parses uploaded status files, posts state changes to the ledger, then deletes the uploaded file.
- Records the approver's confirmation that the previous run's files were deleted.
- Fixed narration: programme code plus cycle, so employer credits are identifiable on statements (plan v3 §2a).

### 4.7 Reporting with suppression

- Aggregate reports for the Programme owner: totals only, minimum cell size 25, enforced in code. Pay-band results are pooled across employers (plan v3 §2f).
- Monthly access report to each employer about its own access (plan v3 §2d).
- Phase 2 reports may be produced as PDFs by staff (plan v3 §3), but the numbers still come from this module so that suppression applies.

### 4.8 Notifications and coach content

- Payday nudge as a local notification with no amount on the lock screen; at most 3 nudges a week; quiet hours (plan v3 §3).
- Push and email with generic text only; SMS only for login codes (plan v3 §2d).
- A locked copy library of scripted flows and 8–12 lessons in English and Hinglish, each reviewed and dated, signed off by counsel (plan v3 §1, §3).

### 4.9 Audit

- Receives events from every module; writes them to write-once storage with the fields in plan v3 §2d, including the hash of the previous event so the chain can be checked.
- No direct identifiers in events. The audit-log specification is in [05-security-privacy.md](05-security-privacy.md).

---

## 5. Logical data model

The model below is **Proposed (not yet decided)** in its fields. The entities and the constraints marked "plan" are fixed by plan v3: unique keys on award lines (at most one line per employee, cycle and award type), append-only signed ledger entries, one participant per account hash, versioned rules.

```mermaid
erDiagram
    EMPLOYER ||--o{ PROGRAMME : "runs"
    PROGRAMME ||--o{ RULEVERSION : "versions"
    PROGRAMME ||--o{ CYCLE : "schedules"
    PROGRAMME ||--o{ EMPLOYEE : "enrols"
    EMPLOYER ||--o{ EMPLOYERUSER : "has"
    EMPLOYEE ||--o{ CONSENT : "gives"
    EMPLOYEE ||--o{ DEVICE : "binds"
    EMPLOYEE ||--o{ NOMINATEDACCOUNT : "nominates"
    NOMINATEDACCOUNT ||--o{ BENEFICIARYTASK : "requires"
    EMPLOYEE ||--o| ALLOCATION : "receives"
    EMPLOYEE ||--o{ EVIDENCE : "submits"
    CYCLE ||--o{ EVIDENCE : "covers"
    EMPLOYEE ||--o{ HIGHWATERSTATE : "tracks"
    CYCLE ||--o{ HIGHWATERSTATE : "at"
    EMPLOYEE ||--o{ AWARDLINE : "earns"
    CYCLE ||--o{ AWARDLINE : "dated to"
    RULEVERSION ||--o{ AWARDLINE : "computed under"
    AWARDLINE ||--o{ LEDGERENTRY : "posts"
    PAYROLLFILE ||--o{ PAYROLLFILELINE : "contains"
    AWARDLINE ||--o{ PAYROLLFILELINE : "appears in"
    PROGRAMME ||--o{ PAYROLLFILE : "produces"
    EMPLOYER ||--o{ AUDITEVENT : "scopes"

    EMPLOYER {
        uuid employer_id PK
        string legal_name
        string programme_code
        string status
    }
    PROGRAMME {
        uuid programme_id PK
        uuid employer_id FK
        string route
        string payday_rule
        string cutoff_rule
        bool randomised
    }
    RULEVERSION {
        uuid rule_version_id PK
        uuid programme_id FK
        decimal match_rate
        decimal cap_per_cycle
        decimal starter_amount
        decimal participation_amount
        timestamp effective_from
    }
    CYCLE {
        uuid cycle_id PK
        uuid programme_id FK
        int cycle_number
        timestamp payday
        timestamp cutoff_t
        timestamp payroll_input_cutoff
        string status
    }
    EMPLOYEE {
        uuid employee_pid PK
        uuid programme_id FK
        string employer_employee_id
        string phone_hash
        string work_email_hash
        string pay_band
        bool experience_attested
        string status
        timestamp last_working_day
    }
    EMPLOYERUSER {
        uuid employer_user_id PK
        uuid employer_id FK
        string role
        bool mfa_enrolled
    }
    CONSENT {
        uuid consent_id PK
        uuid employee_pid FK
        string consent_type
        string text_version
        timestamp given_at
        timestamp withdrawn_at
    }
    DEVICE {
        uuid device_id PK
        uuid employee_pid FK
        string public_key
        timestamp bound_at
        timestamp read_only_until
    }
    NOMINATEDACCOUNT {
        uuid account_id PK
        uuid employee_pid FK
        string account_hash UK
        string masked_number
        string ifsc_enc
        string number_enc
        string name_match_result
        string binding_method
        timestamp verified_at
        timestamp hold_until
        timestamp frozen_at
    }
    BENEFICIARYTASK {
        uuid task_id PK
        uuid account_id FK
        string task_type
        string status
        timestamp due_at
        timestamp confirmed_at
    }
    ALLOCATION {
        uuid allocation_id PK
        uuid employee_pid FK
        string stratum
        string arm
        timestamp revealed_at
    }
    EVIDENCE {
        uuid evidence_id PK
        uuid employee_pid FK
        uuid cycle_id FK
        string object_ref
        string file_hash
        decimal closing_balance
        decimal employer_credits
        string review_status
        bool flagged
        timestamp delete_after
    }
    HIGHWATERSTATE {
        uuid hw_id PK
        uuid employee_pid FK
        uuid cycle_id FK
        decimal adjusted_balance
        decimal high_water_mark
        decimal growth
    }
    AWARDLINE {
        uuid line_id PK
        uuid employee_pid FK
        uuid cycle_id FK
        string award_type
        uuid rule_version_id FK
        decimal current_amount
        string state
        string reason_code
        uuid replaces_line_id
    }
    LEDGERENTRY {
        uuid entry_id PK
        uuid line_id FK
        decimal signed_amount
        string entry_type
        string signature
        timestamp posted_at
    }
    PAYROLLFILE {
        uuid file_id PK
        uuid programme_id FK
        string file_hash
        decimal file_total
        string status
        timestamp generated_at
        timestamp approved_at
    }
    PAYROLLFILELINE {
        uuid file_line_id PK
        uuid file_id FK
        uuid line_id FK
        string beneficiary_ref
        decimal gross_amount
    }
    AUDITEVENT {
        uuid event_id PK
        timestamp utc_time
        string actor_pid
        string actor_role
        string action
        string object_type
        string object_pid
        uuid employer_id FK
        string result
        string request_id
        string prev_hash
    }
```

**Notes on the model.**
- **Unique keys (plan).** AWARDLINE has a unique key on (employee, cycle, award type) among non-superseded lines, so a duplicate can't be created (plan v3 §2a, "at most one line per employee, cycle and award type"). How that key treats a superseded line and its replacement is a detail for the team; the plan's rule is that a corrected line references the original and the original is superseded with a negative entry.
- **Account hash (plan).** NOMINATEDACCOUNT.account_hash is a keyed hash of account number and IFSC with its key in the KMS, unique across all employers.
- **Encrypted fields.** Account number and IFSC are field-encrypted. They leave our system only once, at beneficiary set-up through a one-time link (plan v3 §2d).
- **Research store** holds pseudonymised copies of outcome fields keyed by a research ID; the mapping is held by the data steward. It is not drawn here.
- **Route field.** PROGRAMME.route allows P-Bank, P-Slip and P-Provider so that the schema doesn't need to change later, but the efficacy build implements P-Bank only. P-Slip and P-Provider are out of scope for the efficacy build (plan v3 §3).

---

## 6. Proposed API surface

All endpoints below are **Proposed (not yet decided)**. They show resource groups and the main operations, not final paths. The app API is JSON over TLS with device-bound sessions. The portal and console are server-rendered, so most of their "endpoints" are pages and form posts behind MFA.

| Group | Key operations (Proposed) | Caller | Notes |
|---|---|---|---|
| Auth | `POST /auth/code` (request login code), `POST /auth/verify`, `POST /devices/bind`, `POST /recovery/requests` | App, web recovery form | Rate-limited; never asks for PIN or password |
| Enrolment | `GET /invites/{code}`, `POST /enrolment` (18+, work email, attestation), `GET /enrolment/eligibility` | App | Ineligible invitees get a decline and waiting-list option |
| Consents | `GET /consents`, `POST /consents/{type}`, `DELETE /consents/{type}` | App | Four separate types; each version stored |
| Jar and plan | `GET/PUT /jar`, `PUT /plan` (payday, amount preset) | App | Targets computed on the device |
| Nomination | `POST /accounts`, `POST /accounts/{id}/binding`, `POST /accounts/{id}/change` | App | Change starts a 7-day hold |
| Evidence | `POST /evidence/uploads` (signed upload), `GET /evidence/status` | App | Metadata stripped before upload |
| Progress | `GET /progress`, `GET /awards` (gross amounts, pay dates, expected net only if payroll supplied it) | App | Arms B and C see awards; arm A sees participation-payment status |
| Nudges | `POST /nudges/{id}/outcome` (Done, It failed, Later) | App | Self-reported; not evidence |
| Privacy | `POST /me/data-export`, `POST /me/deletion` | App | Logged as audit events |
| Support | `POST /tickets`, `GET /tickets` | App | In-app only; no evidence images in tickets |
| Ops review | Queue, item view (no-download viewer), accept, reject, flag, second review | Console | Blind to arm |
| Ops ledger | Line view, state history, hold and release with reason code, correction (post negative plus new line) | Console | Corrections only by posting entries |
| Ops recovery | Scripted checklist steps | Console | Every step logged |
| Portal beneficiary | Task list, one-time set-up link, confirm set-up, confirm deactivation | Portal (Payroll approver) | Account details shown once |
| Portal files | Generate file, one-time download, approve, upload status, confirm prior deletion | Portal (Payroll approver) | 48-hour link, watermarked |
| Portal reports | Suppressed totals, monthly access report | Portal (Programme owner) | Minimum cell 25 |

A webhook interface for P-Provider (idempotency key of file ID plus line ID, plan v3 §2a) is out of the MVP.

---

## 7. Monthly award computation and file generation

The sequence below shows one cycle k under P-Bank, using the timings in plan v3 §2a: cutoff T_k = P_k + 7 days, evidence due T_k + 5, review and award by T_k + 10, file approved before C_{k+1}, paid at P_{k+1}, status and reconciliation by P_{k+1} + 3 business days. State names follow plan v3 §2a; the full state machine is in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

```mermaid
sequenceDiagram
    autonumber
    participant SCH as Job scheduler
    participant APP as Mobile app
    participant EVD as Evidence module
    participant OPR as Ops reviewer
    participant LED as Ledger and high-water engine
    participant PRF as Payroll files module
    participant PAY as Payroll approver
    participant EB as Employer bank
    participant AUD as Audit store

    SCH->>APP: At T_k send generic statement reminder
    APP->>EVD: Upload bank statement covering T_k
    EVD->>EVD: Dedupe by file hash and keyed transaction hashes
    EVD->>OPR: Queue item, arm hidden
    OPR->>EVD: Accept with closing balance and employer credits
    EVD->>AUD: Evidence accepted event
    SCH->>LED: By T_k plus 10 run award computation
    LED->>LED: AB = balance minus Credits, G = AB minus H, Match = min of cap and half of G
    LED->>LED: Update H to max of H and AB
    alt Flag, leaver check or account-change hold
        LED->>LED: Line state held with reason code
    else Clear
        LED->>LED: Line state computed then awarded
    end
    LED->>AUD: Award computation event
    LED->>LED: Check reconciliation invariants
    alt Any gap
        LED-->>PRF: Block file generation and alert
    else No gap
        PAY->>PRF: Generate file before C_k plus 1
        PRF->>LED: Lines move to in_file with file ID and hash
        PRF-->>PAY: One-time watermarked link, valid 48 hours
        PAY->>PRF: Approve and confirm prior file deleted
        PRF->>LED: Lines move to approved
        PRF->>AUD: File generated, downloaded and approved events
    end
    PAY->>EB: Run bulk transfer with programme narration
    EB-->>PAY: Bank status
    PAY->>PRF: Upload status file by P_k plus 1 plus 3 business days
    PRF->>LED: Post states such as credited, pending, failed_retry_due
    PRF->>PRF: Delete uploaded status file
    LED->>LED: Reconcile per line, per file and per participant
    LED->>AUD: State change events
```

If the file misses C_{k+1}, it rolls to the next run and pays at P_{k+2}; the award stays dated to cycle k. Late evidence is accepted until T_{k+1}, paid a cycle later and flagged (plan v3 §2a).

---

## 8. Background jobs

All schedules are **Proposed (not yet decided)** unless the plan fixes the deadline they serve.

| Job | Trigger | What it does | Plan basis |
|---|---|---|---|
| Cycle calendar | Onboarding of each employer | Creates cycles from fixed P_k and C_k, computes T_k and deadlines | §2a event timing |
| Payday nudge scheduling | Daily | Schedules local notifications on devices for each participant's payday; enforces 3-a-week cap and quiet hours | §3 |
| Evidence reminders | At T_k and before T_k + 5 | Generic push or email, no amounts | §2a, §2d |
| Award computation | By T_k + 10, after review | Runs the high-water engine for each participant with accepted evidence | §2a, §2b |
| Reconciliation | After every status upload and nightly | Checks per-line, per-file and per-participant invariants; any gap blocks the next file and raises an alert | §2a |
| Retry handling | After status upload | Moves returned lines to `failed_retry_due` for the next run; second failure to `alt_account_required` | §2a |
| Hold release | Hourly | Ends 7-day account-change holds and 72-hour read-only windows when due | §2d |
| Beneficiary deactivation tracker | Daily | Chases employer confirmation within 30 days of exit or account change | §2d |
| Leaver processing | On leaver update | Stops new awards for cycles after the last working day; routes earned amounts to final settlement; removes employer link at 90 days | §2a |
| Evidence and recovery-form retention | Daily | Deletes evidence images after 90 days from payment or research lock, whichever is later; recovery forms 30 days after recovery closes | §2b, §2d |
| Tester-data retention | Once, after the G-V report | Deletes raw tester statements within 30 days | §2d |
| Account erasure | On deletion request | Erases account data within 30 days; records the deletion in the deletion log replayed on restore | §2d |
| Employer access report | Monthly | Produces each employer's own access report from audit events | §2d |
| Research export | At defined points | Writes pseudonymised outcome data to the research store | §2d, §2f |
| Backup and restore test | Daily backups; restore test on a schedule | 35-day retention; restore replays the deletion log before going live | §2d, §4 |

---

## 9. Deployment and environments

Plan v3 §4 says: managed containers in an Indian cloud region, with hosting, KMS, backups and a restore test as an infra package in weeks 1–3 and 10 of Phase 1. Provider, service names and topology below are **Proposed (not yet decided)**.

```mermaid
flowchart TB
    subgraph DEV["Developer and CI"]
        REPO["Source repository"]
        CI["CI: tests, dependency scan, static analysis"]
        REG["Container registry"]
    end

    subgraph REGION["Indian cloud region"]
        subgraph NET["Private network"]
            LB["Load balancer and TLS"]
            C1["App API containers"]
            C2["Portal and console containers"]
            C3["Worker containers"]
        end
        PG[("Managed PostgreSQL with replica")]
        OBJ[("Object store with lifecycle rules")]
        TB[("Tester bucket")]
        RS[("Research schema")]
        WORM[("Write-once audit storage")]
        KMS["KMS"]
        BK[("Backups, separate keys")]
        MON["Logs and metrics, pseudonymous"]
    end

    subgraph OUT["Outside our region"]
        PUSHS["Push services"]
        STORE["App stores"]
    end

    REPO --> CI --> REG --> C1
    REG --> C2
    REG --> C3
    LB --> C1
    LB --> C2
    C1 --> PG
    C2 --> PG
    C3 --> PG
    C1 --> OBJ
    C2 --> OBJ
    C3 --> RS
    C1 --> WORM
    C2 --> WORM
    C3 --> WORM
    C1 --> KMS
    C3 --> KMS
    PG --> BK
    OBJ --> BK
    C1 --> MON
    C2 --> MON
    C3 --> MON
    C3 --> PUSHS
    REG -.->|"mobile build"| STORE
```

**Environments (Proposed).**

| Environment | Data | Purpose |
|---|---|---|
| Local and CI | Synthetic only | Unit and integration tests, including every high-water worked example from plan v3 §2b |
| Staging | Fake data only | Acceptance testing of §3 flows, payroll dry runs per employer with fake data (plan v3 §1), VAPT target |
| Production | Real participants | Pilot; no participant enrolled until the pre-enrolment gate is passed |
| Tester environment | G-V tester panel data only | Separate bucket, separate access; exists only in Phase 0 under the tester protocol |

**Release flow.** Phase 1 ends with code freeze, then final VAPT on the frozen release candidate, then remediation and retest with no new features, then store submission of the retested candidate (plan v3 §1). A redesign of authentication, recovery or the ledger triggers a second retest before submission.

**Restore.** A tested restore is required (plan v3 §4). Any restore replays the deletion log before the system goes live (plan v3 §2d).

---

## 10. Non-functional requirements

Plan v3 does not set numeric targets for availability or latency. The figures below are **Proposed (not yet decided)** and sized for the pilot and for about 50 employers, the range the economic model looks at (plan v3 §2e shows durable break-even at 30 to 44 employers).

| Area | Proposed target | Reasoning |
|---|---|---|
| Availability | 99.5% monthly for app API and portal | Saving is monthly and payday-centred; brief outages are tolerable, but payday and file windows are not |
| Payday windows | No planned maintenance on any employer's payday or the two days before C_k | File approval and nudges are time-bound |
| App API latency | p95 under 500 ms for reads, under 1.5 s for uploads (excluding network) | Small payloads; statement upload is the heavy path |
| Award computation | A full cycle for one employer completes in minutes | At 250 enrolled per employer, this is a small batch |
| Scale | ~50 employers × up to ~250–400 enrolled ≈ 12,500–20,000 participants; about 50 cycle runs a month | Fits a single PostgreSQL primary with a replica; no sharding needed |
| Evidence volume | One statement per participant per cycle, plus baseline and T_3 full statement | Object store sized by count, not throughput |
| Data durability | Backups 35 days; tested restore | Plan v3 §2d, §4 |
| Recovery objectives | RPO under 24 hours, RTO under 8 hours | Proposed; ledger entries are append-only so replay is possible |

The binding constraint at 50 employers is not compute. It is manual review minutes and employer admin (plan v3 §2e). The architecture keeps review fast (queue, dedupe, no-download viewer) and leaves room for PDF parsing and bank signature checks later (plan v3 §2b automation path).

---

## 11. Observability and alerting

Logs and metrics use pseudonymous IDs and never contain amounts (plan v3 §4). Crash reports are PII-scrubbed and kept 90 days; if the crash vendor is outside India, self-host instead (plan v3 §2d).

**Alerts required by plan v3 §4:**
- review-queue age (items approaching T_k + 10);
- reconciliation gaps (which also block the next file);
- payout failures (`failed_retry_due` counts);
- lines stuck in `alt_account_required`.

**Further alerts (Proposed):** file not approved within a set time before C_{k+1}; beneficiary deactivation overdue; audit chain hash mismatch; spikes in failed logins, recovery requests or account changes (account takeover signal); deletion jobs failing; backup or restore-test failure; award-line error rate approaching 2% in a cycle, which is a pilot stopping rule (plan v3 §2f).

**Dashboards (Proposed):** cycle progress per employer, queue health, reconciliation status and holds by reason code, with no per-person amounts outside the access-logged ops console.

---

## 12. Technology choices

| Area | Choice | Status | Rationale |
|---|---|---|---|
| Mobile app | Cross-platform: React Native or Flutter | Open (plan v3 §4) | One codebase for Android and iOS; both can call native modules for the UPI hand-off. The team picks based on skills |
| UPI hand-off | Native module: Android intent to the UPI app; iOS shows details to copy | Decided (plan v3 §3) | iOS intent support differs; plan avoids depending on it **[assumption — verify]** |
| Backend language | Whichever the team knows best | Open (plan v3 §4) | Speed and safety over fashion |
| Database | Managed PostgreSQL | Decided (plan v3 §4) | Unique keys, transactions, mature tooling for an append-only ledger |
| Employer portal | Server-rendered | Decided (plan v3 §4) | Small surface, fewer client-side risks, easy MFA |
| Hosting | Managed containers in an Indian cloud region | Decided in shape; provider open | Data location; low ops overhead |
| KMS | Managed key service in the same region | Shape decided; provider open | Field keys, hash keys, signing keys |
| Job scheduler | In-process scheduler with a durable job table | Proposed (not yet decided) | Fits the monolith; jobs are low volume |
| Statement parsing, OCR, Account Aggregator | Not in MVP | Decided (plan v3 §3) | Manual review first; AA only through a regulated partner later |

---

## 13. Architecture decision records

Short ADRs. "Status: Accepted" means plan v3 decides it; "Proposed" means this document suggests it.

| ADR | Decision | Status | Context and consequence |
|---|---|---|---|
| ADR-01 | We never hold or route user or employer money | Accepted (plan v3 §2a, §2e) | No wallet, no pooled account. Payouts run through the employer's bank under P-Bank. Our failures can delay records, not money |
| ADR-02 | Modular monolith backend | Accepted (plan v3 §4) | One deploy, internal module boundaries; can split later if needed |
| ADR-03 | P-Bank is the only route built for the efficacy pilot | Accepted (plan v3 §2a, §3, §6) | P-Slip states and P-Provider webhooks are designed for in the schema but not built |
| ADR-04 | Append-only signed ledger; corrections by negative entry plus new line | Accepted (plan v3 §2a) | No updates or deletes on ledger rows; reconciliation invariants block files |
| ADR-05 | High-water-mark reward basis computed server-side | Accepted (plan v3 §2b) | The app never computes awards; it only displays them |
| ADR-06 | All stores in an Indian region | Accepted (plan v3 §2d, §4) | Push services are the known exception and carry no amounts or names **[assumption — verify]** |
| ADR-07 | Suppression enforced in code, minimum cell 25 | Accepted (plan v3 §2d, §2f) | No portal query can return an individual; pay-band results pooled across employers |
| ADR-08 | Scripted coach, no free-form AI in the MVP | Accepted (plan v3 §2c, §3) | Locked copy library reviewed by counsel |
| ADR-09 | Manual evidence review with no-download viewer | Accepted (plan v3 §2b, §3) | Reviewer enters extracted values; parsing later |
| ADR-10 | Concealed allocation revealed after baseline acceptance | Accepted (plan v3 §2f) | Randomisation module holds blocks; every reveal logged |
| ADR-11 | Research data in a separate schema with a steward-held linking key | Accepted in principle (plan v3 §2d, §4); physical separation Proposed | Product team cannot relink research rows |
| ADR-12 | Server-rendered employer portal and ops console | Accepted for portal (plan v3 §4); Proposed for console | Same web tier, separate roles and MFA |
| ADR-13 | In-process job scheduler with durable job table | Proposed | Avoids a separate queue service at pilot scale |
| ADR-14 | Monthly files carry beneficiary references, never account numbers | Accepted (plan v3 §2d) | Account details leave us once, at beneficiary set-up |

---

## 14. Gaps and open items

- **Research store separation:** "schema" (plan v3 §4) versus "store" (§2d); see §3.
- **Data steward:** the plan doesn't say who holds the research linking key.
- **Console roles:** the plan names functions, not the Ops reviewer and Support split; a proposed matrix is in [05-security-privacy.md](05-security-privacy.md).
- **NFR targets:** none in the plan; §10 figures are proposals.
- **Payroll interfaces:** how the beneficiary set-up link reaches the employer, and how payroll supplies an authoritative expected net (plan v3 §2a), are not defined.

# DOC: docs/product/05-security-privacy.md
# 05. Security and privacy

Purpose: set out how Finance 101 (working name) protects participants, their money routes and their data, and how each control maps to the legal questions that the opinion gates must settle.

Source: plan v3 §2d (pre-build procurement pack: tester protocol, data-flow map, threat model, recovery, incident plan, audit log, backup erasure, payroll files), §4 (security baseline, monitoring), §2c (opinion gates G-L1, G-L2, G-L3; SEBI coaching matrix; role hypothesis), §2b (controls), §2f (stopping rules, ethics), §3 (MVP spec); exploration summary §6 and §8.

Related documents: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

**Status of this document.** Plan v3 §2d is "draft v0.2" of the procurement pack. Several items, including the MSA, DPA, sub-processor list and policies, are not yet drafted (plan v3 §2d). Every legal statement below carries the **[assumption — verify]** tag from plan v3 and names the gate that owns it. No opinion has been received yet. Where this document goes beyond the plan (for example a role-permission matrix), it is marked **Proposed (not yet decided)**.

---

## 1. Security baseline

From plan v3 §4:

- **OWASP ASVS level 2** for the API, and **OWASP MASVS** for the mobile app.
- **Field encryption** with keys in a KMS.
- **MFA and least-privilege access** for staff and for employer portal users.
- **Device binding** for the app.
- **No ad SDKs.**
- **Dependency scanning and static analysis** in CI.
- **Rate limits** and **tested restores**.

From plan v3 §1, the release discipline is part of the baseline:

- code freeze, then **final VAPT** by an independent firm on the frozen release candidate;
- **remediation and retest**, with no new features during remediation;
- a **second retest** if a fix redesigns authentication, recovery or the ledger;
- **no participant is enrolled** until the final VAPT has no open high or critical finding and ethics approval is granted (the pre-enrolment gate).

Supporting controls (Proposed, to meet ASVS L2): TLS everywhere; certificate pinning in the app; secrets only in the KMS or a secret store; separate keys for the audit store and backups (plan v3 §2d); ledger signing keys in the KMS.

---

## 2. Authentication, authorisation and roles

### 2.1 Authentication

| Who | How | Plan basis |
|---|---|---|
| Employee | Phone number and a one-time login code by SMS (auto-filled), then device binding. The app never asks for a password, UPI PIN or OTP for anything other than our own login | §3, §2d |
| Employee on a new device, same number | Login code, then 72 hours read-only and 7 days with no account or VPA change; old device and registered email are notified | §2d recovery |
| Employee with a new number | Request from the old device, or a web form verified by a code to the registered email plus a fresh statement showing the holder name; old number notified | §2d recovery |
| Programme owner, Payroll approver | Employer portal with MFA | §3 |
| Ops reviewer, Support | Ops console with MFA and least privilege; all access logged | §3, §4 |

### 2.2 Device binding

On first login the app generates a key pair held in the platform's secure hardware where available, and registers the public key with the backend (Proposed). Requests that change money-relevant data are signed by the device key. Money-relevant data includes the nominated account, the VPA, consents and deletion. A new device starts the recovery limits above. Device binding is the main control against the SIM-swap account takeover in the threat model (§6).

### 2.3 Roles and permissions

Plan v3 names the portal's two roles and the console's functions. The matrix below is **Proposed (not yet decided)** and turns them into least-privilege permissions.

| Capability | Employee | Programme owner (HR) | Payroll approver | Ops reviewer | Support |
|---|---|---|---|---|---|
| Own profile, jar, progress, awards | Yes | — | — | — | — |
| Suppressed aggregate reports (min cell 25) | — | Yes | — | — | — |
| Employer's monthly access report | — | Yes | Yes | — | — |
| Beneficiary set-up and deactivation tasks | — | — | Yes | — | — |
| Generate, download, approve match file; upload status | — | — | Yes | — | — |
| See individual balances, transactions, withdrawals or app usage | Own only | Never | Never | Via evidence review only | Never |
| Review evidence (no-download viewer, arm hidden) | — | — | — | Yes | — |
| Hold and release award lines with reason code | — | — | — | Yes | — |
| Post ledger corrections | — | — | — | Yes, second person approves (Proposed) | — |
| Support lookup (status, not evidence images) | — | — | — | Yes | Yes |
| Recovery checklist steps | — | — | — | Yes | Yes (trained staff) |
| See unrevealed allocations | — | — | — | Never | Never |

The employer's view is limited to who is enrolled and the award amounts payroll needs, and only payroll and benefits staff see that, with recorded consent. Managers never see it (exploration summary §7). Employers never see balances, transactions, debts, withdrawals or app usage.

---

## 3. Data classification

**Proposed (not yet decided)** classification, used to pick controls.

| Class | Examples | Controls |
|---|---|---|
| C1 Financial identifiers | Account number, IFSC, VPA | Field encryption; keyed hash for uniqueness; leaves us once at beneficiary set-up; never in logs, files or notifications |
| C2 Financial evidence | Statements (with third-party counterparties), extracted balances, employer credits | Object store with per-object encryption; no-download viewer, watermarks, counterparty masking; retention per plan v3 §2b |
| C3 Money records | Award lines, ledger entries, payroll files | Append-only signed ledger; file controls; access-logged |
| C4 Identity and contact | Name, phone, work email, employee ID, device keys | Field encryption where feasible; minimum use in vendors |
| C5 Research and pseudonymous | Research data, audit logs, backups, pseudonymous metrics | Treated as personal data (plan v3 §2d); key separation; no row-level download |
| C6 Aggregates | Reports with cells of 25 or more | Suppression in code |
| C7 Public content | Lessons, scripted flows | Counsel review; locked copy library |

**Pseudonymous IDs are personal data.** Audit logs, research data and backups are treated as personal data unless G-L3 concludes that what remains cannot reasonably be linked to a person. Employer IDs, timestamps and payroll records could make relinking possible. v2's claim that deleting the lookup leaves logs "unlinked" is withdrawn (plan v3 §2d). **[assumption — verify]** (G-L3)

---

## 4. Data-flow map and retention schedule

Reproduced from plan v3 §2d. Each vendor's processing location must be confirmed from its DPA during Phase 0. Where the table says "India", that is a requirement, not a finding.

| Flow | Data | Destination and location | Protection | Retention |
|---|---|---|---|---|
| App to API | Account data | Our backend, India | TLS, device binding, field encryption | Life of the account; erased within 30 days of deletion |
| Login codes | Phone number and code | SMS gateway, India (DLT registration **[assumption — verify]**) | Code only | Vendor minimum |
| Push | Device token and generic text, with no amounts or names | Google and Apple push services, outside India **[assumption — verify]** | Pseudonymous tokens | Set by the vendor |
| Email | Address and text without amounts | Email vendor, India preferred | DPA | Vendor minimum |
| Crash reports | Device details, scrubbed traces | Vendor, or self-hosted if the vendor is outside India | PII scrubbing | 90 days |
| Support | In-app ticket text | Helpdesk, India preferred | No evidence images | 1 year after closure |
| Name match | Account holder name compared with the profile name | In-house comparison on the statement name. If a penny-drop or verification vendor is used, it gets account number, IFSC and name, under a DPA | Minimum fields; no vendor until G-L3 approves it **[assumption — verify]** | Result only; the vendor deletes the rest per its DPA |
| Evidence | Statements, which include counterparties (third-party data) | Our object store, India | Per-object encryption; no-download viewer; watermarks; counterparty masking where possible; counterparties never extracted | §2b window (until 90 days after the cycle's payment or the research data lock, whichever is later) |
| Tester data | G-V statements and harness logs | Separate bucket, India | Tester protocol | 30 days after the G-V report |
| P-Bank beneficiary set-up | Name, account number, IFSC, employee ID | Employer finance and its bank portal, once per participant | One-time link, never email; employer adds the beneficiary and confirms | Employer deactivates the beneficiary within 30 days of programme exit or an account change, and confirms. Bank-side records are kept as banking law requires, which is outside our control **[assumption — verify]** |
| Account change | New account details; deactivation of the old | Same as set-up | 7-day hold; old-device and email notice | As above |
| Payroll file | Employee ID, name, cycle, award type, gross amount, beneficiary reference | Employer payroll | File controls (§4.1) | Employer deletes it, per the DPA |
| Recovery form | Fresh statement showing the holder name | Our object store, India | Same as evidence | Deleted 30 days after recovery closes |
| Transaction-reference hashes | Keyed hashes for dedupe | Ledger, India | Key held in KMS | With the ledger |
| Reports | Totals, minimum cell size 25 | Programme owner | Suppression enforced in code | Per contract |
| Research data | Pseudonymised data; the linking key is held by a data steward | Separate store, India | No row-level download | The approved period |
| Audit logs | Pseudonymous IDs, employer ID, timestamps | Write-once storage, India | Separate keys | At least 1 year |
| Backups | Everything above that lives in our stores | India | Separate keys | 35 days |

SMS, push and email vendors learn that a person uses the app, and when. To limit this, SMS is used only for login codes and reminder text stays generic (plan v3 §2d).

### 4.1 Payroll file controls

From plan v3 §2d:
- The portal generates a file on demand. The link lasts 48 hours, works once per approver and is watermarked. Files are never sent by email.
- Under P-Bank, account details go to the employer once, at beneficiary set-up. Monthly files carry beneficiary references, not account numbers.
- We parse uploaded status files and then delete them.
- The employer deletes downloaded files when the run closes, except records the law requires. The approver confirms this when approving the next file.

### 4.2 Data-flow diagram with trust boundaries

```mermaid
flowchart LR
    subgraph DEVICE["Trust boundary: employee device"]
        APP["Finance 101 app"]
        UPIAPP["UPI app"]
    end

    subgraph OURS["Trust boundary: Finance 101, India region"]
        API["Backend API"]
        OBJ[("Evidence and recovery object store")]
        PG[("Operational DB and ledger")]
        RES[("Research store, pseudonymised")]
        AUD[("Write-once audit store")]
        BAK[("Backups, 35 days")]
        CONSOLE["Ops console, no-download viewer"]
    end

    subgraph TESTER["Trust boundary: tester panel, Phase 0 only"]
        TBKT[("Separate tester bucket")]
    end

    subgraph EMPLOYER["Trust boundary: employer"]
        PORTAL["Employer portal sessions"]
        PAYR["Payroll"]
        EBANK["Employer bank portal"]
    end

    subgraph VENDORS["Trust boundary: vendors"]
        SMS["SMS gateway, India"]
        PUSH["Push services, outside India"]
        MAIL["Email vendor"]
        DESK["Helpdesk"]
        CRASH["Crash reporting"]
    end

    subgraph STEWARD["Trust boundary: data steward"]
        KEY["Research linking key"]
    end

    BANKS["Employee banks"]

    APP -->|"account data over TLS, device-signed"| API
    APP -->|"statements, metadata stripped"| OBJ
    APP -->|"scrubbed crash traces"| CRASH
    APP -->|"hand-off, no PIN seen by us"| UPIAPP
    UPIAPP --> BANKS
    API --> PG
    API --> AUD
    PG --> BAK
    OBJ --> BAK
    CONSOLE -->|"view only, access-logged"| OBJ
    PG -->|"pseudonymised outcomes"| RES
    KEY -.->|"held apart"| RES
    API -->|"login code only"| SMS
    API -->|"generic text, no amounts or names"| PUSH
    API -->|"text without amounts"| MAIL
    API -->|"ticket text, no images"| DESK
    API -->|"totals, min cell 25"| PORTAL
    API -->|"one-time link: name, account, IFSC, employee ID"| PORTAL
    API -->|"monthly file: beneficiary ref, gross amount"| PORTAL
    PORTAL --> PAYR
    PAYR --> EBANK
    EBANK -->|"credit with programme narration"| BANKS
    PORTAL -->|"status file, deleted after parsing"| API
```

The two flows that cross the employer boundary carry the most risk: the one-time beneficiary set-up link (full account details, once) and the monthly file (references and gross amounts). Everything else that reaches the employer is suppressed totals.

---

## 5. Interim tester-panel protocol

Needed before any real statement is collected, and approved by privacy counsel by W4 (plan v3 §2d, §1 gate G-L3). It governs the throwaway UPI harness (step 0.4) and the G-V adversarial evidence test (step 0.5).

- **Who:** adult volunteers, not employees of any prospect. Each signs a written consent naming the purpose (the G-V test and the UPI harness only).
- **Notice:** what is collected, who sees it, how long it is kept, and how to withdraw.
- **Redaction:** testers may redact counterparty names before upload. Our viewer masks counterparties where the format allows.
- **Handling:** a separate storage bucket in India, a no-download viewer, two named reviewers, and access logs.
- **Retention:** raw statements are deleted within 30 days of the G-V report. Only the aggregate results and the forgery corpus are kept, with genuine statements excluded from the corpus.
- **Withdrawal:** deletion within 7 days of a request.

Our likely role for the tester panel is fiduciary, under the tester protocol (plan v3 §2c role hypothesis) **[assumption — verify]** (G-L3).

---

## 6. Threat model

From plan v3 §2d, with the module that carries each control (see [04-architecture.md](04-architecture.md)).

| Threat | Scenario | Controls | Test | Module |
|---|---|---|---|---|
| Account takeover | SIM swap, then changing the nominated account to divert P-Bank payouts | Device binding. An account change needs name-matched re-verification, a 7-day hold, and notice to the old device and email | Recovery drill; VAPT | Identity; Nomination |
| Forged or replayed evidence | Edited or shared statements | §2b controls (global dedupe, second reviewer on flags, seeded items, T_3 full statement cross-check); monthly cap | G-V; seeded items | Evidence |
| Recycled savings | Withdraw and redeposit to earn again | High-water rule | G-V scripted cases | Ledger |
| Wrong VPA | Payments to a VPA that doesn't reach the nominated account | Binding test (§2b) | G-V | Nomination |
| Shared accounts | Two participants nominate one account | One participant per account hash | G-V | Nomination |
| Insider misuse | A reviewer copies statements | Two named reviewers; no-download viewer; access logs reviewed weekly | Log audit | Evidence; Audit |
| Employer over-reach | A manager asks for individual data | Contract; portal roles; suppression in code; access report to the employer | Tabletop | Reporting; Identity |
| Beneficiary-record leak | Account details persist in a treasury portal | Deactivation duty and confirmation; DPA audit right | Contract audit | Nomination |
| Payroll file leak | A CSV left on a shared drive | File controls (§4.1) | Contract audit right | Payroll files |
| Support impersonation | A scammer poses as us | Support only in the app. We never call and never ask for an OTP, PIN or password | Copy review | Notifications |
| Vendor incident | Push service, helpdesk or verification vendor breached | Minimal content; DPAs | Vendor review | All |
| Re-identification | Research data or logs linked back to people | Key separation; no free text; small-cell suppression; treated as personal data | Ethics review | Reporting; Research store |

**Residual risks worth naming.** Under P-Bank, employer credits reveal a participant's arm, so blinding is partial and payroll can work out a participant's arm from the award lines; the research consent says so (plan v3 §2b, §2f). Bank-side beneficiary records persist outside our control **[assumption — verify]**. Push vendors outside India learn that a device has the app **[assumption — verify]**.

---

## 7. Recovery design

From plan v3 §2d:

- **Lost device, same number:** the user logs in on the new device with a login code. The app is read-only for 72 hours, and the account and VPA can't change for 7 days. The old device and the registered email are told.
- **New number:** the user requests the change from the old device if they still have it. Otherwise they use a web form, verified by a code to the registered email and a fresh statement showing the holder name. The old number is told.
- **Payouts keep going to the account already verified.**
- **Trained ops staff** handle recovery from a scripted checklist, never by phone, and every step is logged.

The recovery form's statement is stored like evidence and deleted 30 days after recovery closes (plan v3 §2d).

### 7.1 Account-change hold

Changing the nominated account or the VPA restarts verification and starts a 7-day hold (plan v3 §2b). During the hold, any award line that would pay to the account moves to `held` with the account-change reason code. The employer gets a deactivation task for the old beneficiary and a set-up task for the new one. The account-change reward rule (frozen old AB, transfers in from the old account counted as credits) is in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

```mermaid
sequenceDiagram
    autonumber
    participant U as Employee app
    participant ID as Identity module
    participant NOM as Nomination module
    participant LED as Ledger
    participant OLD as Old device and email
    participant OPR as Ops reviewer
    participant PAY as Payroll approver
    participant AUD as Audit store

    U->>ID: Request account change, device-signed
    ID->>ID: Check device binding and read-only window
    alt Device in 72-hour read-only window or 7-day lock
        ID-->>U: Refuse, explain when change is allowed
    else Allowed
        ID->>NOM: Start change
        NOM->>OLD: Notice of account change
        NOM->>LED: Hold open lines with account-change reason
        NOM->>AUD: Account change requested event
        U->>NOM: Upload statement for new account
        NOM->>OPR: Name-match and binding review
        OPR->>NOM: Verified
        Note over NOM: 7-day hold runs from verification
        NOM->>PAY: Task to deactivate old beneficiary and set up new one
        PAY->>NOM: Confirm deactivation and set-up
        NOM->>AUD: Beneficiary confirmations
        alt Hold ends with no dispute from old device or email
            NOM->>LED: Release held lines to awarded
            LED->>AUD: State change events
        else User reports it was not them
            NOM->>NOM: Cancel change, keep old verified account
            NOM->>OPR: Open recovery checklist
            NOM->>AUD: Change cancelled event
        end
    end
```

The diagram shows the order of steps; the exact point at which the 7-day hold starts (request or verification) is **Proposed (not yet decided)**. Plan v3 says that the change "restarts verification and starts a 7-day hold" without fixing that point.

---

## 8. Audit-log specification

From plan v3 §2d.

**Logged events:**
- staff and employer logins, and role changes;
- evidence viewed, accepted or rejected;
- award computations and state changes;
- file generation, download, approval and upload;
- report views and exports;
- consent changes, and account or VPA changes;
- deletion requests and completions;
- rule-version changes and allocation reveals.

**Fields:** event ID, UTC time, the actor's pseudonymous ID and role, action, object type and pseudonymous ID, employer ID, result, request ID, and the hash of the previous event.

**Rules:**
- No direct identifiers in the log. Erasure deletes the link in the main database. The remaining entries are still treated as personal data and kept only for the stated period.
- Write-once storage in India, kept for at least 1 year. The CERT-In minimum is 180 days **[assumption — verify]** (G-L3).
- Each employer gets a monthly report of its own access.
- Insider-misuse control: reviewer access logs are reviewed weekly (plan v3 §2d threat model).

**Proposed (not yet decided):** a daily job verifies the hash chain and alerts on any break; audit keys are separate from operational keys.

---

## 9. Incident plan

From plan v3 §2d.

- **Severity levels:**
  - **Sev 1:** exposure of financial data or wrong payouts.
  - **Sev 2:** a breach of the privacy wall or a vendor incident.
  - **Sev 3:** availability.
- **Roles:** the technical founder leads the incident; the commercial founder runs communications. The grievance officer, counsel on call and the employer contacts named in each DPA are also involved.
- **Response:** triage within 1 hour, then contain and assess.
- **Notifications:**
  - CERT-In within its window for reportable incidents, believed to be 6 hours **[assumption — verify]** (G-L3);
  - the Data Protection Board and affected users as the DPDP Rules require **[assumption — verify]** (G-L3);
  - employers as each DPA requires.
- **A Sev 1 incident pauses matches.**
- **Exercises:** run a tabletop before pilot 1 and after major changes. Hold a post-incident review within 10 business days.

The pilot stopping rules (plan v3 §2f) overlap with incidents: any exposure of individual financial data, or unauthorised disclosure of individual data to employer staff outside authorised payroll roles, pauses enrolment or matches. More than 2% wrong award lines in a cycle does the same. Detail is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

```mermaid
sequenceDiagram
    autonumber
    participant MON as Monitoring and alerts
    participant TL as Technical founder, incident lead
    participant CL as Commercial founder, comms
    participant CO as Counsel and grievance officer
    participant SYS as Platform
    participant CERT as CERT-In
    participant DPB as Data Protection Board
    participant EMPC as Employer DPA contacts
    participant USR as Affected users

    MON->>TL: Alert or report received
    TL->>TL: Triage within 1 hour, set severity
    alt Sev 1, financial data exposed or wrong payouts
        TL->>SYS: Pause matches and block next file
        TL->>CO: Engage counsel on call
        CO->>CERT: Report within window, believed 6 hours, to verify
        CL->>EMPC: Notify per DPA
        CO->>DPB: Notify as DPDP Rules require, to verify
        CL->>USR: Notify as required, plain language
    else Sev 2, privacy wall breach or vendor incident
        TL->>SYS: Contain, revoke access, rotate keys if needed
        TL->>CO: Assess reportability
        CL->>EMPC: Notify per DPA
    else Sev 3, availability
        TL->>SYS: Restore service, protect payday and file windows
    end
    TL->>SYS: Contain and assess, preserve audit evidence
    TL->>CL: Post-incident review within 10 business days
```

---

## 10. Backup erasure

From plan v3 §2d: deleted records leave the backups when those backups expire after 35 days. Any restore replays the deletion log before the system goes live. Backups use separate keys and stay in India. Account erasure completes within 30 days of a deletion request in live systems; the 35-day backup window means a deleted record can survive in backups for up to that period, which the privacy notice should state (Proposed). G-L3 owns whether this meets the erasure duty **[assumption — verify]**.

What erasure does not remove, by design:
- extracted values and keyed hashes that stay with the ledger (plan v3 §2b), needed for money records and dedupe;
- audit events, which carry no direct identifiers but are still personal data and are kept for their stated period;
- employer-side records the law requires, and bank-side beneficiary records outside our control **[assumption — verify]** (counsel and employer finance, 0.6 workshops).

---

## 11. Privacy-by-design controls

| Control | What it does | Plan basis |
|---|---|---|
| Separate consents | Terms, sponsorship sharing, research, notifications are four separate consents, each withdrawable | §3 |
| "What your employer sees and never sees" | Screen before enrolment, setting out the wall | §3 |
| Suppression in code | Employer reports are totals with a minimum cell size of 25; pay-band results pooled across employers | §2d, §2f |
| Pseudonymous IDs treated as personal data | Audit logs, research data, backups | §2d |
| Research key separation | Linking key held by a data steward; no row-level download | §2d |
| No free text to models | No free-form AI; scripted coach | §2c, §3 |
| Counterparties never extracted | Viewer masks counterparty names where the format allows | §2b, §2d |
| Generic notifications | Lock-screen nudge with no amount; push and email with no amounts or names; SMS only for login codes | §2d, §3 |
| No ad SDKs | No third-party trackers in the app | §4 |
| Minimal payroll files | Beneficiary references, not account numbers | §2d |
| 18+ gating | Age check at sign-up | §3; exploration summary §6 |
| Voluntary sponsorship | Kept outside performance or management processes; pressure-to-enrol reports are a stopping rule | Exploration summary §7; plan v3 §2f |

**Role hypothesis for G-L3** (plan v3 §2c). Counsel decides; DPDP may allow joint fiduciaries **[assumption — verify]** (G-L3).

| Purpose | Our likely role |
|---|---|
| Account, coaching, reminders, support, security | Fiduciary |
| Eligibility and match calculation (the employer sets the rules, we set the means) | Fiduciary or joint fiduciary |
| Match file, beneficiary set-up and payment | We disclose with consent; the employer is fiduciary for payroll and its bank records |
| Aggregate reports | Fiduciary, producing suppressed totals |
| Research | Fiduciary, possibly jointly with the reviewing institution |
| G-V tester panel | Fiduciary, under the tester protocol |

---

## 12. Compliance mapping

Every row is a question for counsel, not a conclusion. No signed opinion exists yet. Gates are due at W10 (G-L1, G-L2, G-L3), with the tester protocol approved by W4 (plan v3 §1).

| Area | What we believe applies | How the product responds | Status | Owning gate |
|---|---|---|---|---|
| DPDP Act and Rules | The DPDP Act and Rules as in force govern our processing of employee data **[assumption — verify]** | Consent screens, layered notice, separate consents, role table, retention schedule, deletion jobs, masking, 18+ gating | Dates, duties and breach timelines to verify | G-L3 |
| Consent in employment | The basis for processing employee data, including consent given in an employment setting, needs counsel's view **[assumption — verify]** | Sponsorship voluntary; "What your employer sees" screen; stopping rule on pressure to enrol | Open | G-L3 |
| Joint fiduciaries | DPDP may allow joint fiduciaries **[assumption — verify]** | Role hypothesis table; DPA roles per purpose | Open | G-L3 |
| Third-party data in statements | Counterparty names are third-party personal data **[assumption — verify]** | Never extracted; masked where possible; tester redaction | Open | G-L3 |
| Pseudonymous and research data | Treated as personal data unless counsel concludes otherwise **[assumption — verify]** | Key separation; no row-level download; retention limits | Open | G-L3 |
| Cross-border processing | Vendors processing outside India (push services) need review **[assumption — verify]** | Generic content only; India-required vendors elsewhere | Open | G-L3 |
| IT Act and SPDI Rules | Apply to the extent they still apply alongside DPDP **[assumption — verify]** | Field encryption, access control, security baseline | Open | G-L3 |
| CERT-In directions | Reportable incidents within a window believed to be 6 hours; log retention minimum believed to be 180 days **[assumption — verify]** | Incident plan; audit logs kept at least 1 year | Open | G-L3 |
| SEBI adviser boundary | Emergency-fund coaching that touches no securities falls outside SEBI's adviser rules **[assumption — verify]** | SEBI coaching matrix; scripted coach; no product names; locked copy library; no-advice warranty | Open | G-L1 |
| RBI | Whether any route, the UPI hand-off, account checks, payouts or the participant-funding mechanism needs RBI authorisation **[assumption — verify]** | We never hold or pool money; no wallet; P-Bank pays from the employer's bank; we never see PIN or OTP | Open | G-L1 |
| Online Gaming Act 2025 | Bans online money games of chance or skill and payment processing for them (source S5, verified); how it applies is for counsel **[assumption — verify]** | No chance-based mechanics; no coins, vouchers or lotteries; streaks without loss alerts | Scope verified; application open | G-L1 |
| Lottery, prize-chit and deposit laws | No issue expected **[assumption — verify]** | No chance, no pooling, no deposits taken | Open | G-L1 |
| Dark-patterns guidelines (2023) | Nudges must be checked against them **[assumption — verify]** | At most 3 nudges a week; quiet hours; [Skip] always offered; no loss alerts; withdrawals never questioned | Open | G-L1 |
| Permitted marketing claims | Counsel fixes a schedule of permitted claims **[assumption — verify]** | No efficacy or "verified" claims until gates allow | Open | G-L1 |
| Tax and employment treatment | Tax character and TDS of match, starter and participation payments; PF, gratuity and bonus treatment; whether awards may lapse **[assumption — verify]** | Show gross; expected net only from payroll; `lapsed` only if G-L2 permits | Open | G-L2 |
| Banking record retention | Bank-side beneficiary records kept as banking law requires **[assumption — verify]** | Employer deactivation duty and confirmation | Open | Counsel and employer finance, 0.6 workshops (plan v3 §2g); informs G-L2 |
| DLT registration for SMS | Needed for login-code SMS **[assumption — verify]** | SMS only for login codes | Open | Technical founder, step 0.10 (plan v3 §2g) |
| App-store finance policies | May restrict a flow **[assumption — verify]** | Feasibility check before G0 | Open | Step 0.10 (not a legal gate) |
| Account Aggregator | Data goes only to regulated entities (exploration summary §6) **[assumption — verify]** | Out of MVP; only through a regulated partner later | Open | Counsel, before any AA work |

Note on the last four rows: plan v3 §2g assigns bank-side retention, DLT, app-store and Account Aggregator checks to owners rather than to G-L1, G-L2 or G-L3. They are listed here for completeness.

**Covenant.** The board policy adopts the covenant word for word: revenue comes only from transparent employer or consumer service fees, with no sale of user data or attention and no lending, investment, insurance, adviser-referral or spending-linked commission (plan v3 §1 step 0.1). This removes the commercial incentive for most of the threats to the SEBI boundary and to privacy.

---

## 13. Gaps and conflicts found

- **Audit retention.** Plan v3 sets "at least 1 year" and cites a CERT-In minimum of 180 days **[assumption — verify]**. These agree in direction, but the maximum retention is not set; this matters because audit logs are personal data.
- **Hold start point.** Plan v3 does not say whether the 7-day account-change hold starts at the request or at verification.
- **Console roles.** Plan v3 names "two named reviewers" and "trained ops staff" but does not split Ops reviewer and Support permissions; §2.3 proposes a split.
- **Backup erasure versus 30-day erasure.** Live erasure within 30 days, backups expire at 35 days; G-L3 should confirm this is acceptable.

# DOC: docs/product/06-money-flow-and-ledger.md
# 06. Money flow, award rule and ledger

How employer money reaches a participant's savings account without passing through us, how each award is computed, and how every award line is tracked until it is settled.

Source: plan v3 §2a (money flow, routes, timing, current-state model, reconciliation, edge cases), §2b (high-water rule, worked examples, evidence, binding), §2d (payroll files, beneficiary set-up, data-flow map), §2e (participant-funding mechanism), §2f (arms and participation payment).

Related: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

---

## 1. Parties and the "we never hold money" principle

Five parties take part in the money flow (plan §2a):

| Party | Role in the money flow |
|---|---|
| **Employee** (participant) | Owns the salary account and a separate nominated savings account, in their own name. Moves their own money with their own UPI app. |
| **Finance 101** (working name), the app operator | Computes awards, builds files, reconciles and reports in aggregate. **Never holds money.** Never sees a UPI PIN or OTP. |
| **Programme owner (HR)** | Owns the programme at the employer. Sees suppressed totals only. |
| **Payroll approver** (employer payroll and finance) | Approves each payroll file, sets up beneficiaries, and pays from the employer's bank. |
| **Authorised payout provider** | Used only under P-Provider, which is out of the MVP. |

The principle is simple. Employer money never enters our accounts. The match, starter, participation payments and on-cost are the employer's money. They never pass through our accounts or appear in our revenue (plan §2e). Our only revenue is the employer's service fee. G-L1 must confirm whether any route needs RBI authorisation **[assumption — verify]**.

The company never pays participant amounts from its own funds, even if an employer defaults. In that case we escalate under the contract and tell affected participants plainly what is owed and by whom (plan §2e).

### Money flow diagram

Solid arrows are money. Dotted arrows are data or instructions. No solid arrow touches Finance 101.

```mermaid
flowchart LR
    subgraph EMPSIDE["Employee"]
        SAL["Salary account"]
        UPI["Employee's UPI app"]
        NOM["Nominated savings account (own name, not salary)"]
    end
    subgraph EMPLOYER["Employer"]
        HR["Programme owner (HR)"]
        PAY["Payroll approver"]
        EBANK["Employer bank"]
        FUND["Secured participant funds (approved mechanism)"]
    end
    subgraph CO["Finance 101 (app operator, holds no money)"]
        APP["Employee app"]
        BE["Backend and ledger"]
        PORTAL["Employer portal"]
    end

    SAL -->|"Employee's own saving"| UPI
    UPI -->|"Employee's own saving"| NOM
    FUND -->|"Funds the payout"| EBANK
    EBANK -->|"Bulk transfer with programme narration (P-Bank)"| NOM

    APP -.->|"Payday nudge, opens UPI app"| UPI
    NOM -.->|"Bank-generated statement uploaded by employee"| APP
    APP -.->|"Evidence"| BE
    BE -.->|"Award lines"| PORTAL
    PORTAL -.->|"Payroll file (beneficiary references)"| PAY
    PAY -.->|"Approves and instructs payment"| EBANK
    PAY -.->|"Status file"| PORTAL
    PORTAL -.->|"Suppressed totals"| HR
```

---

## 2. The three payout routes

Route names are P-Bank, P-Slip and P-Provider. They are not the pilot arms (A, B, C), which are described in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

| Route | Former name | How the employer pays | When used |
|---|---|---|---|
| **P-Bank** | A2 | Bulk bank transfer from the employer into the nominated account, with a fixed narration made of the programme code and the cycle | **Every efficacy pilot.** The default route |
| **P-Slip** | A1 | A gross payslip line inside net salary | **Operational pilots only.** No efficacy claim and no "employee-funded" claim |
| **P-Provider** | B | An authorised provider pays from an account the employer owns and prefunds **[assumption — verify]** | **Out of the MVP** |

**Why P-Bank for efficacy.** The fixed narration makes every employer credit identifiable on the participant's statement, so it can be excluded from the adjusted balance (§4). That is what lets us measure the employee's own saving. The cost is that employer finance holds the participant's account number and IFSC from beneficiary set-up onwards. Privacy controls for that are in [05-security-privacy.md](05-security-privacy.md).

**Why P-Slip can't measure efficacy.** Once a payslip award is moved into the fund, it can't be told apart from the employee's own money. P-Slip awards use the same high-water rule, but computed on total fund growth.

**One route for efficacy.** Every employer counted towards the efficacy sample uses P-Bank. If gate G-R fails for P-Bank, the efficacy study can't run as designed, and the founders choose between operational pilots on P-Slip (priced as such, no efficacy claims), a redesign that measures total balance growth (registered separately), or stopping.

---

## 3. The cycle timeline

Each employer fixes two dates at onboarding:
- **P_k**: payday for cycle k.
- **C_k**: the payroll input cut-off for cycle k.

| Event | When |
|---|---|
| Cutoff **T_k** (balance snapshot) | P_k + 7 days |
| Evidence due | T_k + 5. Late evidence is accepted until T_{k+1}; its award is paid a cycle later and flagged |
| Review and award | By T_k + 10 |
| File approved | Before C_{k+1}; otherwise it rolls to the next run |
| Paid | P_{k+1}, or P_{k+2} if rolled. The award stays dated to cycle k |
| Status and reconciliation | P_{k+1} + 3 business days |

In plain terms: on payday the employee saves; a week later we take the balance snapshot; the employee has five days to upload a statement; we review and fix the award within ten days of the cutoff; payroll approves it before the next cut-off; and the money lands on the next payday.

### One P-Bank cycle

```mermaid
sequenceDiagram
    participant EMP as Employee
    participant APP as App
    participant BE as Backend
    participant OPS as Ops reviewer
    participant PAY as Payroll approver
    participant BANK as Employer bank
    participant NOM as Nominated account

    Note over EMP,NOM: Payday P_k
    APP->>EMP: Local notification "It's payday" (no amount)
    EMP->>APP: Choose Move, Half or Skip
    APP->>EMP: Open UPI app (Android) or show details to copy (iOS)
    EMP->>NOM: Employee moves own money via UPI
    EMP->>APP: Done, It failed, or Later
    Note over EMP,NOM: Cutoff T_k = P_k + 7 days
    EMP->>APP: Upload bank-generated statement (due T_k + 5)
    APP->>BE: Evidence with metadata stripped
    BE->>BE: Global dedupe and account-hash check
    BE->>OPS: Queue item (arm label hidden)
    OPS->>BE: Accept, reject or flag closing balance at T_k
    BE->>BE: Compute AB, G_k, Match_k and H_k
    BE->>BE: Line moves computed to awarded (by T_k + 10)
    BE->>PAY: Portal file link (48 hours, one use, watermarked)
    PAY->>BE: Approve file before C_(k+1)
    PAY->>BANK: Instruct bulk transfer with programme narration
    BANK->>NOM: Credit gross award on P_(k+1)
    PAY->>BE: Upload status file
    BE->>BE: Parse, reconcile, delete status file (P_(k+1) + 3 business days)
    BE->>APP: Award state update
    APP->>EMP: ₹X from your employer, before tax
```

The app shows the gross amount, "₹X from your employer, before tax". An expected net figure appears only when payroll supplies an authoritative calculation. Otherwise the app adds "Tax is deducted as your payroll applies it" (plan §2a).

---

## 4. The high-water-mark reward rule

### Definitions (plan §2b)

- **Credits_t**: cumulative employer credits identified on statements since the baseline, net of any reversals. For P-Bank these are the *actual* amounts credited with the programme narration, whatever the gross award was. Transfers in from a former nominated account also count here.
- **AB_t (adjusted balance)**: the balance at time t minus Credits_t.
- **H_0**: AB at the baseline.

### Formulas

For each cycle k:

```
G_k     = AB(T_k) − H_{k−1}
Match_k = min(cap, 50% × max(0, G_k))
H_k     = max(H_{k−1}, AB(T_k))
```

For arm B, the cap is ₹500 a cycle. Arm C gets the same match plus a ₹500 starter in the first payroll after enrolment. Arm A gets no match and a fixed ₹1,000 participation payment (see §9 and [07-pilot-and-analytics.md](07-pilot-and-analytics.md)).

### Properties

- **H only rises.** Money that was withdrawn and put back can never earn twice.
- **Withdrawals are never questioned**, never reverse an earned award, and never lower H.
- **No carry-forward.** Growth above the cap in one cycle doesn't carry into later cycles, which keeps the employer's cost predictable. Carry-forward is an option the founders can add later.
- **The research outcome is separate.** The primary outcome is AB at T_3 minus AB at baseline, at least ₹1,500. It doesn't use H, so the payment rule can't distort it. The two can diverge in withdraw-and-rebuild cases, and the analysis reports how often.

### Worked examples (plan §2b, reproduced exactly)

Arm B; cap ₹500 a cycle; baseline AB = ₹0, so H_0 = ₹0.

| Case | T_1 | T_2 | T_3 | Matches |
|---|---|---|---|---|
| Steady saver | AB ₹1,000 | AB ₹2,000 | AB ₹3,000 | ₹500, ₹500, ₹500 |
| Lump sum | AB ₹5,000 | ₹5,000 | ₹5,000 | ₹500, then 0, then 0 (no carry-forward) |
| Withdraw and rebuild (R2 #5) | Deposits ₹500: AB ₹500, H ₹500 | Withdraws ₹500: AB ₹0, H stays ₹500 | Redeposits ₹500: AB ₹500, so G = 0 | ₹250, 0, 0. v2's formula paid ₹250 again at T_3 |
| Late evidence | No statement for T_1 | A statement covering T_1 and T_2 arrives before T_2's deadline | — | Cycle 1 is computed from the T_1 balance on that statement and paid a cycle late. If T_1 can't be read, cycle 1 earns nothing and growth is measured at T_2 against H_0 |
| Employer-credit reversal | Match ₹250 credited, then returned by the bank | — | — | Credits_t falls by ₹250 when the return posts, so AB is unchanged. The line moves to `failed_retry_due` |
| Tax withholding | Gross award ₹500; TDS taken through salary; ₹500 credited by P-Bank | — | — | The ₹500 credit is excluded. If payroll nets the TDS off the transfer instead (say ₹450 credited), ₹450 is excluded. Either way the exclusion uses the actual credit |
| Account change | At T_1, old account AB ₹2,000, H ₹2,000 | Change verified mid-cycle: the old account's final AB is frozen at ₹2,000. The new account's baseline balance B_new is ₹300 | New account balance ₹1,800, including ₹1,000 moved from the old account | AB = 2,000 (frozen) + (1,800 − 300 − 1,000 transferred in) = ₹2,500; G = ₹500 → match ₹250 |

Reading the steady saver: at T_1, G = 1,000 − 0 = 1,000, so the match is min(500, 500) = ₹500 and H becomes ₹1,000. The same happens at T_2 and T_3.

Reading the lump sum: at T_1, G = 5,000, so 50% is ₹2,500, capped to ₹500. H becomes ₹5,000. At T_2 and T_3, G = 0.

**Account-change rule.** It needs the old account's statement up to the change date, and the transfer from the old account must be identifiable on the new statement. If either is missing, the new account starts fresh: H_new equals AB_new at verification, and the frozen balance is dropped from later cycles. Any change to the account or VPA restarts verification and starts a 7-day hold.

### Award engine pseudocode

The plan fixes the rule; the code structure below is **Proposed (not yet decided)**. Amounts are in paise to avoid rounding drift (Proposed).

```text
CAP = 500_00            # ₹500 per cycle, arm B and C (paise)
RATE = 0.5

function adjusted_balance(participant, t):
    # One "segment" per nominated account, oldest first.
    ab = 0
    for seg in participant.account_segments:
        if seg.closed and seg.frozen_ab is not null:
            ab += seg.frozen_ab                  # old account, frozen at change
        else if seg.active:
            bal      = statement_balance(seg, t)          # from accepted evidence
            emp_cred = employer_credits(seg, since=seg.baseline_date, until=t)
                       # actual credited amounts with programme narration,
                       # net of reversals (returns reduce the total)
            moved_in = identified_transfers_from_old(seg, until=t)
            ab += bal - seg.baseline_balance - emp_cred - moved_in
    return ab
    # For the first account, baseline_balance is 0 here and H_0 = AB at baseline.

function on_account_change_verified(participant, old_seg, new_seg):
    start_hold(participant, days=7, reason="account_change_hold")
    if has_statement_to_change_date(old_seg) and transfer_identifiable(new_seg):
        old_seg.frozen_ab = adjusted_balance_of_segment(old_seg, change_date)
        new_seg.baseline_balance = balance_at_verification(new_seg)   # B_new
        # H is unchanged; segments are summed
    else:
        # Fresh start: drop the frozen balance from later cycles
        old_seg.frozen_ab = null
        new_seg.baseline_balance = balance_at_verification(new_seg)
        participant.H = adjusted_balance(participant, verification_date)  # H_new = AB_new

function compute_cycle(participant, k):
    if participant.arm == "A": return none          # arm A has no match
    if exists_line(participant, cycle=k, type="match"): return existing  # dedupe
    if cycle_closes_after(participant.last_working_day, k): return none   # leaver
    ev = accepted_evidence_covering(participant, T[k])
    if ev is none:
        if now() < T[k+1]: return wait_for_late_evidence
        else: create_line(k, "match", 0, state="computed", note="no_evidence")
              return                                  # cycle earns nothing; H unchanged
    ab  = adjusted_balance(participant, T[k])
    G   = ab - participant.H
    m   = min(CAP, RATE * max(0, G))
    participant.H = max(participant.H, ab)            # H never falls
    line = create_line(k, "match", m, rule_version=order_form.rule_version,
                       state="computed", late=ev.is_late)
    if any_hold(participant) or ev.flagged:
        transition(line, "held", reason_code)
    else:
        transition(line, "awarded")
    return line
```

Notes on the pseudocode:
- Evidence for each cycle is computed in cycle order. Late evidence for T_1 is processed before T_2, so H is correct when T_2 is computed.
- If late evidence makes the T_1 balance unreadable, cycle 1 earns nothing and T_2 is measured against H_0, as the plan states.
- Whether a zero-amount line is posted for a cycle with no award is **Proposed (not yet decided)**. Posting one keeps an explicit record per cycle.

---

## 5. Evidence, binding and controls (summary)

Full detail is in [05-security-privacy.md](05-security-privacy.md); the parts the ledger depends on are:

- **Evidence standard:** a bank-generated statement, preferably a downloaded PDF, showing a masked account number matching the nominated account, the holder's name, a date range covering the cutoff, and the closing balance and transactions. Single-line crops are rejected. At T_3 we request one statement from baseline to T_3 and cross-check it.
- **Binding the destination:** where the UPI app supports paying to account number and IFSC **[assumption — verify]**, the UPI destination is built from the verified details. A user-entered VPA is accepted only if the G-V harness proves a binding method that shows *payments to the VPA* land in the nominated account.
- **Global duplicate detection:** file hashes, image fingerprints, keyed hashes of transaction references, and one participant per account via a keyed hash of account number and IFSC.
- **Gate G-V:** at most 1 forgery accepted out of at least 100, genuine rejections at most 10%, the high-water engine reproduces every scripted case above, and destination binding has no false pass. If G-V fails, no cash is conditioned on evidence.

---

## 6. The award current-state model

Every award line (match, starter or participation payment) is in exactly one state at a time (plan §2a).

| Group | State | Meaning |
|---|---|---|
| Outstanding | `computed` | Calculated; not yet fixed |
| Outstanding | `held` | Reason code: evidence flag, leaver check or account-change hold |
| Outstanding | `awarded` | Gross amount and rule version fixed |
| Outstanding | `in_file` | In a payroll file, with file ID and hash |
| Outstanding | `approved` | Approved by payroll |
| Outstanding | `payslip_recorded` | Gross line recorded on the payslip for TDS (per G-L2) |
| Outstanding | `transfer_initiated` | Batch and line reference issued |
| Outstanding | `pending` | Bank has not confirmed |
| Outstanding | `failed_retry_due` | Failed or returned; one retry is due in the next run |
| Outstanding | `alt_account_required` | Second failure. The participant is asked to verify an alternate account in their own name; the amount stays owed |
| Terminal | `credited` | Bank confirms the credit |
| Terminal | `paid_in_final_settlement` | The leaver was paid through final settlement |
| Terminal | `rejected` | Payroll rejected it before payment, with a reason. Followed by a corrected line, or by escalation under the contract |
| Terminal | `superseded` | Replaced by a corrected line; its negative entry is posted |
| Terminal | `lapsed` | Only if G-L2 explicitly permits it for that award type, and only after the alternate-account and final-settlement routes are exhausted |
| Terminal | `recovered` | An overpayment was recovered as G-L2 allows |

### Allowed transitions

The plan names the states and their meanings. The exact transition table below is derived from those meanings and is **Proposed (not yet decided)** until the ledger is designed against the G-L2 opinion.

| From | To | Trigger |
|---|---|---|
| `computed` | `awarded` | Evidence accepted, no hold |
| `computed` | `held` | Evidence flag, leaver check or account-change hold |
| `held` | `awarded` | Hold cleared |
| `held` / `computed` / `awarded` | `superseded` | Correction posts a replacement line |
| `awarded` | `in_file` | Included in a generated payroll file |
| `in_file` | `approved` | Payroll approves the file |
| `in_file` / `approved` | `rejected` | Payroll rejects the line before payment |
| `approved` | `payslip_recorded` | Gross recorded on payslip for TDS, where G-L2 requires it |
| `approved` / `payslip_recorded` | `transfer_initiated` | Batch and line reference issued |
| `transfer_initiated` | `pending` | Awaiting bank confirmation |
| `transfer_initiated` / `pending` | `credited` | Bank confirms |
| `transfer_initiated` / `pending` / `credited` | `failed_retry_due` | First failure or return (a return after credit is the reversal case in §4) |
| `failed_retry_due` | `in_file` | Retry included in the next run |
| `failed_retry_due` (on second failure) | `alt_account_required` | Second failure |
| `alt_account_required` | `in_file` | Alternate account in the participant's own name verified |
| any outstanding state | `paid_in_final_settlement` | Participant left; paid in final settlement |
| `alt_account_required` | `lapsed` | Only if G-L2 permits, after alternate-account and final-settlement routes are exhausted |
| `credited` | `recovered` | Overpayment recovered as G-L2 allows |

```mermaid
stateDiagram-v2
    [*] --> computed
    computed : Outstanding, calculated not fixed
    held : Outstanding, reason-coded hold
    awarded : Outstanding, gross and rule version fixed
    in_file : Outstanding, in payroll file with ID and hash
    approved : Outstanding, approved by payroll
    payslip_recorded : Outstanding, gross on payslip for TDS
    transfer_initiated : Outstanding, batch and line reference issued
    pending : Outstanding, bank not confirmed
    failed_retry_due : Outstanding, one retry due next run
    alt_account_required : Outstanding, second failure, amount still owed
    credited : Terminal, bank confirms credit
    paid_in_final_settlement : Terminal, leaver paid in final settlement
    rejected : Terminal, payroll rejected before payment
    superseded : Terminal, replaced by corrected line
    lapsed : Terminal, only if G-L2 permits
    recovered : Terminal, overpayment recovered

    computed --> awarded
    computed --> held
    held --> awarded
    computed --> superseded
    held --> superseded
    awarded --> superseded
    awarded --> in_file
    in_file --> approved
    in_file --> rejected
    approved --> rejected
    approved --> payslip_recorded
    approved --> transfer_initiated
    payslip_recorded --> transfer_initiated
    transfer_initiated --> pending
    transfer_initiated --> credited
    pending --> credited
    pending --> failed_retry_due
    transfer_initiated --> failed_retry_due
    credited --> failed_retry_due
    failed_retry_due --> in_file
    failed_retry_due --> alt_account_required
    alt_account_required --> in_file
    held --> paid_in_final_settlement
    awarded --> paid_in_final_settlement
    failed_retry_due --> paid_in_final_settlement
    alt_account_required --> paid_in_final_settlement
    alt_account_required --> lapsed
    credited --> recovered
    credited --> [*]
    paid_in_final_settlement --> [*]
    rejected --> [*]
    superseded --> [*]
    lapsed --> [*]
    recovered --> [*]
```

The diagram shows the main leaver paths only; per the table, any outstanding state may move to `paid_in_final_settlement`.

**Other routes.** P-Slip has its own row set (`in_run` → `run_finalised` → `settled_in_net_pay`) with the same invariants. P-Provider adds `requested`, `accepted`, `processing` and `reversed`, driven by webhooks with an idempotency key of file ID plus line ID. Neither is in the efficacy build.

---

## 7. Signed ledger entries and corrections

- Ledger entries are **append-only and signed**. A line's state changes are recorded as entries; nothing is edited in place.
- **A correction never edits a line.** It posts a negative entry against the original (moving it to `superseded`, current amount zero) and a new positive line that references it.
- Each line carries: employee, cycle, award type, gross amount, rule version, state, file ID and file hash once filed, and batch and line reference once transferred. The exact column list and signing scheme are **Proposed (not yet decided)**; see [04-architecture.md](04-architecture.md).
- Database uniqueness enforces **at most one line per employee, cycle and award type** (a superseded line and its replacement are linked, so the replacement is the one current line).
- Every award computation and state change is written to the audit log (pseudonymous IDs, no amounts in logs).

---

## 8. Reconciliation invariants (P-Bank)

Terminal means no further *planned* step. Exactly two bank-driven events can move a terminal line, and each is logged with the bank reference: a bank return after credit (`credited` → `failed_retry_due`), and an overpayment recovered under G-L2 (`credited` → `recovered`). Plan v3 §2a was amended on 2026-12-21 to say this. No other terminal state ever changes.

| Level | Invariant |
|---|---|
| **Per line** | The signed sum of a line's entries equals its current amount. A superseded line's current amount is zero, so a voided original and its replacement are never double-counted |
| **Per file** | The file total equals the sum of current amounts across all lines in the file, grouped by state as (`credited` + `paid_in_final_settlement` + `recovered`) + (`in_file` + `approved` + `payslip_recorded` + `transfer_initiated` + `pending` + `failed_retry_due` + `alt_account_required`) + `rejected` + `lapsed` |
| **Per participant** | Total awarded equals total paid plus outstanding plus lapsed |

**Any gap blocks the next file.** Monitoring alerts fire on reconciliation gaps, payout failures and lines stuck in `alt_account_required` (plan §4).

---

## 9. Payroll file and status file

### Payroll file (plan §2d)

Contents are fixed by the plan; the layout is not.

| Field | Notes |
|---|---|
| Employee ID | Employer's own identifier |
| Name | As on the beneficiary record |
| Cycle | The cycle the award is dated to (stays k even if paid at P_{k+2}) |
| Award type | Match, starter or participation payment |
| Gross amount | The gross promise |
| Beneficiary reference | Set up once; **monthly files never carry account numbers** |

**Proposed (not yet decided) layout and extras:** file ID, file hash, line ID, rule version, programme narration string (programme code plus cycle), file-level total and line count, in CSV with a header row.

File controls:
- The portal generates the file on demand. The link lasts 48 hours, works once per approver and is watermarked. Files are never sent by email.
- Under P-Bank, account details go to the employer once, at beneficiary set-up, through a one-time link. The employer adds the beneficiary and confirms.
- The employer deletes downloaded files when the run closes, except records the law requires. The approver confirms this when approving the next file.

### Status file

The plan says payroll sends status back and we parse uploaded status files, then delete them. Its fields are not specified in plan v3.

**Proposed (not yet decided) status file fields:** file ID, line ID, employee ID, outcome (approved, rejected with reason, payslip recorded, transfer initiated, credited, failed or returned), batch and line reference, bank value date, amount actually transferred (needed for the TDS-netting case), and failure or rejection reason code.

---

## 10. Edge cases

| Case | Handling |
|---|---|
| **Duplicates** | At most one line per employee, cycle and award type. Global evidence dedupe and one participant per account hash stop the same money or account earning twice |
| **Leavers** | Earned awards and any participation payment due are paid in final settlement (`paid_in_final_settlement`). No new awards for cycles that close after the last working day. The account continues free, and the employer link is removed 90 days later |
| **Disputes** | Answered in-app within 5 business days. We own calculation, payroll owns payment execution, and the banks own UPI failures. A calculation error is fixed by a correction (§7) |
| **Failed transfer** | First failure or return: `failed_retry_due`, one retry in the next run. On a return after credit, Credits_t falls by the returned amount, so AB is unchanged |
| **Second failure** | `alt_account_required`. The participant verifies an alternate account in their own name; the amount stays owed |
| **Alternate account** | Verification follows the same name match and binding rules; a change restarts verification with a 7-day hold, notice to the old device and email, and employer beneficiary deactivation within 30 days |
| **Rejected by payroll** | `rejected` with a reason, followed by a corrected line or escalation under the contract |
| **Overpayment** | Recovered only as G-L2 allows (`recovered`). Withdrawals never reverse an earned award |
| **Lapse** | Only if G-L2 explicitly permits it for that award type, and only after the alternate-account and final-settlement routes are exhausted. **An earned award never lapses by default** |
| **Late evidence** | Accepted until T_{k+1}; paid a cycle later and flagged |
| **Rolled file** | Not approved before C_{k+1}: rolls to the next run, paid at P_{k+2}, still dated to cycle k |
| **Employer default** | Escalate under the contract; tell affected participants plainly what is owed and by whom. We never pay from our funds |

---

## 11. Participant-funding mechanism

Before enrolment, every employer obligation to participants must be secured by a mechanism G-L1 and G-L2 approve, without the money passing through the company (plan §2e; G0 condition 2). Obligations include match, starter, participation payments, tax and on-cost.

Options, in order of preference:
1. **Prepayment to an authorised third party**, such as an escrow or trustee, released against approved files **[assumption — verify]**.
2. **A ring-fenced budget the employer controls:** a dedicated cost centre approved by the CFO, plus an irrevocable written undertaking in the order form to pay all earned and participation amounts. Backed by a contractual remedy and, where counsel advises, a bank guarantee.
3. **Another mechanism** counsel approves.

**Pilot budget ceiling per employer** (250 enrolled at 2:2:1):
- arm A: 100 × ₹1,000 participation payment = ₹1.0 lakh;
- arm B: 100 × ₹1,500 maximum match = ₹1.5 lakh;
- arm C: 50 × ₹2,000 = ₹1.0 lakh;
- **total ₹3.5 lakh plus on-cost**, all secured under the mechanism.

Arm A's ₹1,000 is paid in the first P-Bank run after T_3, whatever the participant saved, provided they haven't withdrawn from the research. Leavers receive it in final settlement.

# DOC: docs/product/07-pilot-and-analytics.md
# 07. Pilot design and product analytics

The pre-registered efficacy pilot that decides whether the employer match works, and the product analytics and employer reporting that sit alongside it.

Source: plan v3 §2f (pre-registered pilot), §2b (adjusted balance and evidence), §2d (reports, suppression, research data), §2e (pilot budget), §1 Phase 2 and Phase 3; exploration summary §5 (north star and metrics) and §8 (overrides).

Related: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

---

## Part 1. The pre-registered pilot

The pilot is a randomised study at three employers on the P-Bank route. It answers one question: does a 50% match on growth above a high-water mark (arm B) make more people build an emergency fund than the app and reminders plus a fixed participation payment (arm A)? Its result drives the Phase 3 decision in [08-delivery-roadmap.md](08-delivery-roadmap.md).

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
| **A** | The app and payday reminders, plus a **fixed participation payment of ₹1,000**. Paid in the first P-Bank run after T_3, whatever the participant saved, provided they haven't withdrawn from the research. Leavers receive it in final settlement |
| **B** | The app and reminders, plus a 50% match on growth above the high-water mark, capped at ₹500 a cycle. This is the default commercial package |
| **C** | B, plus a ₹500 starter in the first payroll after enrolment |

**Why a fixed payment.** Plan v2's waitlist matched arm A's saving *after* T_3, which gave arm A a reason to hold off saving during the trial. A fixed amount, named in the consent and the registration, removes that reason. An expected unconditional payment can still have a small income effect, so the amount and timing are fixed before registration and not changed afterwards.

**Open question for the statistician and ethics reviewer:** whether every arm gets the same participation payment.
- Paying all arms keeps everything except the match equal, but adds about ₹1.5 lakh per employer.
- Paying arm A only is cheaper and still removes the delay incentive, but gives arm A a small cash difference.

The default is **arm A only**.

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
    RAND --> ARMA["Arm A: app, reminders, ₹1,000 participation payment"]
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
    RULE --> GO["Go"]
    RULE --> INC["Inconclusive"]
    RULE --> OUT["Effect ruled out"]
    T3 --> PAYA["Arm A paid in first P-Bank run after T_3"]
```

### 1.6 Primary outcome

**AB at T_3 minus AB at baseline is at least ₹1,500.** AB (adjusted balance) excludes identified employer credits ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §4). The threshold is to be confirmed from discovery data before registration.

The primary outcome is a balance measure and doesn't use the high-water mark H, so the payment rule can't distort it. In withdraw-and-rebuild cases the outcome and the award can differ; the analysis reports how often.

### 1.7 Controlling estimand and analysis

| Element | Specification |
|---|---|
| Contrast | B against A |
| Estimand | Intention-to-treat (ITT) risk difference. Missing T_3 evidence counts as not achieved |
| Estimator | Linear probability model with arm and stratum fixed effects, HC2 robust errors and a 95% CI |
| Sensitivity | Multiple imputation; Lee bounds for the effect among people who submit evidence |

### 1.8 Decision rule (registered; the statistician to confirm)

The outcomes are **mutually exclusive**:
- **Go:** the lower 95% CI bound for B − A is above 0, **and** the point estimate is at least 7 ITT points.
- **Effect ruled out:** the upper 95% CI bound is below 7 ITT points.
- **Inconclusive:** anything else.

Any Go result has an upper bound above 7, so it can't also be ruled out.

At the planned sample the point-estimate condition doesn't bind. Clearing zero already needs an estimate above about 9.5–10 points (1.96 × SE, with SE about 4.8–5.1 points). The condition starts to matter only above about 257 per arm. It exists so that a larger extension cohort can't turn a commercially small effect into a Go.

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
- survey items on borrowing in order to save and on feeling pressured.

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
- **Leaving:** participants who leave keep the awards they have earned and any participation payment due.
- **What employers see:** totals only, with a minimum cell size of 25. Pay-band results are pooled across employers.

### 1.14 Pilot budget

Per employer at 250 enrolled at 2:2:1: arm A 100 × ₹1,000 = ₹1.0 lakh; arm B 100 × ₹1,500 maximum match = ₹1.5 lakh; arm C 50 × ₹2,000 = ₹1.0 lakh; total ₹3.5 lakh plus on-cost, all secured by the participant-funding mechanism ([06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §11).

---

## Part 2. Product analytics

Product analytics measures whether the product is working for users and employers day to day. It is separate from the research analysis, which runs on pseudonymised data in a separate store with no row-level download (plan §2d).

### 2.1 North star

From the exploration summary §5, as revised in §8:

> **Users with a verified contribution streak into their nominated account**, tracked as four separate stages: buffer created → time it lasted → drawdown → rebuilt.

Only **verified** contributions count, meaning growth shown on accepted bank-generated evidence. Using the fund in a real emergency is success, not failure, and we never ask users to justify a withdrawal. Net financial improvement stays a research outcome until we have data that can verify it.

### 2.2 KPI definitions

Definitions below turn the exploration-summary metrics into measurable terms. Where plan v3 does not fix the definition, it is **Proposed (not yet decided)**.

| Metric | Definition | Status |
|---|---|---|
| **North star: verified streak** | Participants whose accepted evidence shows AB growth (G > 0 against the previous cycle's AB, not against H) in consecutive cycles, counting one flex month every six months as in the app's streak | Proposed |
| Stage 1: buffer created | Participants whose AB first reaches 1 month of their chosen essential costs | Proposed |
| Stage 2: time it lasted | Days from buffer created until AB first falls below that level | Proposed |
| Stage 3: drawdown | A cycle where AB falls (a withdrawal). Counted, never questioned | Proposed |
| Stage 4: rebuilt | After a drawdown, AB returns to its previous high (H) | Proposed |
| Savings rate | Verified AB growth per cycle as a share of self-reported take-home pay band midpoint, reported in aggregate only | Proposed |
| % with 1 and 3 months covered | Share of active participants whose AB covers 1 month and 3 months of chosen essential costs | Exploration §5 |
| Recurring saves active after 90 days | Share of participants with a reported or verified save in the third cycle | Exploration §5 |
| Early non-emergency withdrawals | Tracked only from optional survey items, never by questioning the user | Exploration §5; method Proposed |
| Change in high-cost debt | Tracked separately, by survey only | Exploration §5 |
| Lesson → action within 7 days | Share of lesson completions followed by a save or plan change within 7 days | Exploration §5 |
| Invite-to-randomised conversion | Randomised ÷ invited, per employer | Plan §2f |
| Evidence submission rate | Cycles with accepted evidence ÷ cycles due, per arm | Plan §2f |
| Cost to serve | Review minutes per submission, tickets per participant, employer admin hours | Plan §1 step 2.5 |

**Guardrails** (exploration §5): nudge opt-outs, reward cost per rupee still saved, complaints, and breaches of the advice boundary. Operational guardrails from plan v3: award-line error rate (stop at more than 2% in a cycle), review-queue age, reconciliation gaps and payout failures.

### 2.3 Analytics event taxonomy

**Status: Proposed (not yet decided).** The plan fixes the privacy rules; the event list is a proposal for the build team.

**PII rule (binding, from plan §2d and §4):**
- No amounts, balances, names, phone numbers, emails, account numbers, IFSCs, VPAs or free text in any analytics event, log or metric.
- Actors are identified by pseudonymous IDs only. Employer ID is allowed.
- No arm label in product analytics (Proposed): arm stays in the research store so dashboards can't unblind reviewers.
- Pay band is not sent with product events (Proposed); pay-band analysis uses the research store.
- No ad SDKs. Analytics data is personal data and follows the retention schedule.

| Event | Trigger | Properties |
|---|---|---|
| `invite_opened` | Employer link or code opened | employer_id, channel |
| `signup_completed` | Phone login and code verified | employer_id |
| `eligibility_checked` | 18+, work email and experience self-attestation answered | result (eligible, declined), reason_code |
| `waitlist_joined` | Ineligible invitee joins consumer waiting list | reason_code |
| `consent_changed` | Any of the four consents granted or withdrawn | consent_type (terms, sponsorship, research, notifications), action |
| `employer_view_screen_seen` | "What your employer sees and never sees" shown | — |
| `account_nominated` | Nomination submitted | method (account_ifsc, vpa) |
| `account_verified` | Name match and binding passed or failed | result, failure_code |
| `account_change_requested` | User starts an account or VPA change | — |
| `baseline_evidence_submitted` | Baseline statement uploaded | file_type |
| `baseline_evidence_reviewed` | Reviewer decision | result (accepted, rejected, flagged), reason_code |
| `allocation_revealed` | Arm revealed after baseline accepted | — (arm in audit log and research store only) |
| `plan_set` | Payday and plan amount preset chosen | preset_id (not the amount) |
| `payday_nudge_shown` | Local payday notification fires | cycle |
| `payday_nudge_action` | User taps a choice | choice (move, half, skip) |
| `upi_handoff_opened` | App opens UPI app or shows copy details | platform |
| `save_reported` | Return from UPI app | outcome (done, failed, later) |
| `cycle_evidence_submitted` | Cycle statement uploaded | cycle, late (true, false) |
| `cycle_evidence_reviewed` | Reviewer decision | cycle, result, reason_code |
| `award_state_changed` | Ledger state transition | cycle, award_type, from_state, to_state |
| `milestone_reached` | AB reaches 1 or 3 months of costs | milestone |
| `streak_updated` | Streak extended, flexed or reset | status |
| `drawdown_detected` | AB falls between cycles | cycle |
| `rebuild_detected` | AB returns to previous high | cycle |
| `lesson_started` / `lesson_completed` | Lesson opened or finished | lesson_id, language |
| `coach_flow_completed` | Scripted coach flow finished | flow_id, button_id |
| `notification_settings_changed` | Opt in or out of nudges | setting, value |
| `support_ticket_opened` | In-app ticket created | category |
| `dispute_opened` / `dispute_resolved` | Award dispute raised or answered | cycle, owner (calculation, payroll, bank), days_open |
| `deletion_requested` / `deletion_completed` | Erasure request lifecycle | — |
| `survey_submitted` | Survey answered | survey_id (answers held in research store) |

### 2.4 Employer reporting

Employers see **suppressed totals only**. The programme owner role in the portal sees aggregate reports; the payroll approver sees only what payroll needs to pay.

Rules (plan §2d, §2f):
- **Minimum cell size 25**, enforced in code. Any cell below 25 is suppressed.
- **Pay-band results are pooled across employers**, never reported per employer.
- No individual-level data, no small groups, no arm-level breakdown that could identify people below the cell size.
- Each employer gets a **monthly report of its own access** (from the audit log).
- Reports are delivered as PDFs in Phase 2 (manual).

Employers do learn who is enrolled, because payroll pays them. That knowledge is limited to payroll staff with recorded consent (exploration §8), and consent explains that payroll can work out a participant's arm from award lines.

**Proposed (not yet decided) report contents:** invited, enrolled and active counts; evidence submission rate; share reaching 1 and 3 months of costs; total awards by state (awarded, paid, outstanding); support and dispute volumes; and, after data lock, the registered B vs A result for the pooled study.

# DOC: docs/product/08-delivery-roadmap.md
# 08. Delivery roadmap, economics, risks and decisions

The phased path from gates to a pilot decision, with what each phase costs, what can go wrong, what has been decided, and which runbooks operations needs.

Source: plan v3 §1 (phases, gates, G0 scenarios, critical path, Phase 1 work breakdown), §2e (economics and cash), §5 (risk register), §6 (founder decisions); §2a, §2d and §2f for runbook scope.

Related: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

---

## 1. Phases at a glance

| Phase | Length | Purpose | Ends with |
|---|---|---|---|
| **0. Gates and demand test** | 22–40 weeks; no production build | Close legal, verification, route, statistics and pricing gates; sign three P-Bank pilots | **G0** |
| **1. Build** | Planned 14 weeks (10 build + 2 VAPT + 2 remediation and retest), after staffing | Build the MVP, freeze, test, fix, submit | Phase 1 exit (the pre-enrolment gate) |
| **2. Pilot run** | About 18 weeks | Enrol, run three cycles, measure, pay, report | Phase 2 exit |
| **3. Decide** | — | Apply the registered decision rule and the commercial tests | Go, Inconclusive, or Stop |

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
| G-L1 Regulatory | W10 | Written opinion meets the acceptance criteria, including the participant-funding mechanism | Redesign the affected flows; re-gate |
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

The plan fixes weeks, not calendar dates. The chart below uses a **notional start date (week 1 = 2027-01-04) for illustration only**; read it in weeks. Phase 0 is shown for the base scenario (G0 at W30). Phase 1 and 2 bars follow the plan's work breakdown; their exact placement within the phase is illustrative.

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
    Code freeze and final VAPT                     :p13, after p12, 14d
    Remediation and retest                         :p14, after p13, 14d
    Payroll dry runs with fake data                :p15, 2027-11-15, 21d
    Final ethics approval and pre-registration     :p16, 2027-11-15, 28d
    Store submission and incident tabletop         :p17, 2027-11-29, 14d
    Pre-enrolment gate                             :milestone, pe, 2027-12-13, 0d

    section Phase 2
    Enrolment window 14 days                       :p21, 2027-12-13, 14d
    Three cycles to T_3                            :p22, after p21, 84d
    T_3 evidence window and data lock              :p23, after p22, 14d
    Analysis and reports and arm A payments           :p24, after p23, 14d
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
    G0 -->|"Yes"| P1["Phase 1 build, freeze, VAPT, retest"]
    P1 --> PEG{"Pre-enrolment gate: no open high or critical VAPT finding and ethics approved?"}
    PEG -->|"No"| FIX["Fix, second retest or re-review; enrolment waits"]
    FIX --> PEG
    PEG -->|"Yes"| P2["Phase 2 pilot, three cycles"]
    P2 --> P3{"Phase 3 decision"}
    P3 --> GO["Go: raise next round, post-results sales cycle, automate"]
    P3 --> INC["Inconclusive: one registered extension cohort"]
    P3 --> STOP["Stop the match model; paid consumer tier only if retention supports it"]
    G0F --> STOP
```

---

## 4. Critical path

Advisers and tester protocol (W1–4) → opinions (W10) → evidence test and route gate (W12) → statistics, ethics pre-review and pricing (W14) → signatures (W22–40) → G0 → named team starts (target within 4 weeks) → build → code freeze → final VAPT → remediation and retest → store submission and final ethics approval → payroll dry runs → enrolment.

---

## 5. Phase 1: build

Planned at 14 weeks: **10 build weeks, then 2 weeks of final VAPT, then 2 weeks of remediation and retest.** It assumes 3 engineers and a half-time designer. The 14 weeks are an estimate, to be replaced by the named team's person-loaded schedule (G0 condition 5). Critical items are marked \*.

| Package | Wks | Depends on | Effort | Owner | Risk |
|---|---|---|---|---|---|
| \*Identity, consents, device binding, recovery | 1–4 | G-L3 texts | M | code | Recovery edge cases |
| \*Nomination, destination binding, payday nudge, UPI hand-off | 2–5 | 0.4 | M | code | App variance |
| \*Evidence capture, review console, global dedupe, retention jobs | 3–7 | G-V | L | code | Review usability |
| \*Ledger: high-water engine, award rules, current-state model, reconciliation | 4–8 | G-R, G-L2 | L | code | Ledger errors |
| \*Randomisation service with concealed allocation | 5–7 | G-S | S | code | Low |
| \*Match and status files; portal with two roles and MFA | 6–9 | Ledger | M | code | Scope |
| Lessons and scripts; counsel copy review | 1–10 | G-L1 | M | process, vendor | Review delay |
| Monthly payday streak and progress screens | 7–9 | Ledger | S | code | Low |
| Hosting, KMS, backups, restore test | 1–3, 10 | — | S | infra | Low |
| \*Code freeze, then final VAPT | 11–12 | Build | M | vendor | Late findings |
| \*Remediation and retest; no new features | 13–14 | VAPT | M | code, vendor | A redesign needs a second retest |
| \*Store submission of the retested release candidate; incident tabletop | 14–15 | Retest | S | process, vendor | Store review delay |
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
| 2.7 | Arm A participation payments in the first P-Bank run after T_3 | process, vendor |
| 2.8 | Renewal proposals at the post-pilot price | process |

**Phase 2 exit:** data locked; registered analysis complete and reports delivered; participation payments made; renewal decisions recorded with their contract values; gross margin computed from measured cost to serve.

Pilot design detail is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

## 7. Phase 3: decide

The outcomes are mutually exclusive.

| Outcome | Conditions | Decision |
|---|---|---|
| **Go** | Efficacy rule is Go; at least 2 of 3 employers sign renewals or expansions at or above the minimum ACV; measured gross margin at least 60% at the renewal price, counting only automation already built; no stop event unresolved | Raise the next round; run the post-results sales cycle; automate review triage and match files |
| **Inconclusive** | Efficacy rule is Inconclusive, and at least 2 renewals at the minimum ACV | One extension only: a second registered cohort at the renewing employers, same rule, sample size fixed in advance. No efficacy claims meanwhile. If still inconclusive, treat the effect as not shown: sell the operational product without efficacy claims or stop |
| **Effect ruled out**, or fewer than 2 renewals at the minimum ACV, or G0 failed | — | Stop the match model. Test the paid consumer tier only if retention supports it; otherwise stop |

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
- Employer budget ceiling at 250 enrolled: ₹3.5 lakh plus on-cost (detail in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) §11).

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
| 11 | The match discourages emergency withdrawals | L–M | M | Copy; survey item | A survey signal goes to ethics review |
| 12 | A VAPT finding needs a redesign | M | M | Code freeze; 2 weeks of reserved remediation; second retest | Enrolment waits; pilot fees refundable only for a launch failure on our side |
| 13 | Ethics rejects the design late | L | H | Pre-review before G0 | Fix and re-review before enrolment |
| 14 | Fixed cost ramps faster than employers arrive | M | H | Employer-count P&L; automate review before about 25 employers | Contribution below F(n) for 3 months after the first crossing |

---

## 10. Decision log

The founder accepted the 12 v2 defaults on 2026-12-20. On **2026-12-21** the founder approved every changed and new decision below and reconfirmed the ₹15 lakh minimum ACV. All 14 rows are decided; conditional items still depend on the gates named in them.

| Decision | v3 default | Status |
|---|---|---|
| Payout route | P-Bank for every efficacy pilot; P-Slip for operational pilots only; P-Provider out of the MVP | CHANGED, approved 2026-12-21 |
| Commercial package | Match-only. B against A is primary; C is a secondary comparison | Accepted 2026-12-20 |
| Reward basis | Growth above a high-water mark of adjusted balance, capped per cycle, no carry-forward | CHANGED, approved 2026-12-21 |
| Arm A compensation | A fixed ₹1,000 participation payment after T_3, secured. Whether all arms get it is for the statistician and ethics reviewer | CHANGED, approved 2026-12-21 |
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

---

## 11. Operational runbooks

Plan v3 requires support, recovery and incident runbooks to be **rehearsed before Phase 1 exit**, and lists manual Phase 2 work (contracts, HR invite copy, reconciliation follow-up, leaver updates, PDF reports). The runbook set below groups that work. Runbooks marked *Proposed* are not named as runbooks in the plan, but cover processes the plan defines.

| Runbook | Covers | Status |
|---|---|---|
| **Support** | In-app tickets only; never phone, never ask for OTP, PIN or password; dispute answers within 5 business days; ownership split (we own calculation, payroll owns payment execution, banks own UPI failures) | Required (Phase 1 exit) |
| **Recovery** | Lost device with same number (72-hour read-only, 7-day account and VPA freeze, notices); new number via old device or web form with email code and fresh statement; scripted checklist, every step logged | Required (Phase 1 exit) |
| **Incident** | Severity levels 1–3; technical founder leads, commercial founder communicates; triage within 1 hour; CERT-In, Data Protection Board, users and employers notified as required **[assumption — verify]**; severity 1 pauses matches; post-incident review within 10 business days | Required (Phase 1 exit) |
| **Evidence review** | Queue handling, standard checks, second-reviewer flags, seeded submissions monthly, blinding to arm | Proposed |
| **Payroll cycle and reconciliation** | File generation and approval before C_{k+1}, status-file upload and parsing, the three reconciliation invariants, a gap blocks the next file, follow-up with payroll | Proposed |
| **Failed transfer and alternate account** | `failed_retry_due` retry, `alt_account_required` outreach and verification, final-settlement escalation | Proposed |
| **Beneficiary set-up and deactivation** | One-time link, employer confirmation, deactivation within 30 days of exit or account change | Proposed |
| **Leavers** | Final settlement of earned awards and participation payment; no new awards after last working day; employer link removed after 90 days | Proposed |
| **Stopping-rule review** | Cycle-1 safety and operations review with no efficacy look; pause triggers; ethics escalation | Proposed |
| **Deletion and backup restore** | Erasure requests, 35-day backup expiry, replaying the deletion log before any restore goes live | Proposed |
| **Employer default** | Contract escalation and plain notice to participants of what is owed and by whom | Proposed |
| **Monthly employer access report** | Producing each employer's report of its own access from the audit log | Proposed |
