# Plan v3: employer-sponsored goal-based savings coach (India)

**Amendment 2026-12-21 (multi-goal).** The founder clarified that the product builds savings for *each goal a user has*, not only an emergency fund. Decisions:
1. **One nominated account, many goal jars.** Goals are labels in the app; the user allocates the account's balance across them. Allocation is user-declared and not verified. One statement a month still covers everything.
2. **The match applies to all goals** through total growth of the account above H, with the same cap. The employer funds saving, not specific purchases.
3. **The emergency jar is created by default,** and the coach suggests a 1-month buffer before other goals. It's a suggestion, not a requirement.
4. **Spending a goal's money is celebrated** as a completed goal (user-declared). It never claws back a match.
5. **H resets at each programme-year renewal** to the adjusted balance at the previous year's last accepted cutoff (§2b). The 3-cycle pilot is unaffected.
6. **Goals are cash savings goals only,** named by the user (for example a phone, fees, travel, a festival or a wedding). No investment, insurance or loan goals (§2c matrix).

The research outcome (§2f) is unchanged: it measures total adjusted-balance growth in the nominated account.

**Amendment 2026-12-21 (growing money).** The founder wants Finance 101 to help users grow their money, not only hold it. Decisions:
1. **Teach, give tools and hand off; never advise or sell.** All three ship in the MVP:
   - **Growth lessons:** inflation, interest, compounding, FDs and RDs, mutual funds and SIPs, risk and time horizon, and how to check that a platform or adviser is SEBI-registered. Factual, dated and counsel-reviewed, with no product, fund, bank or platform names.
   - **Calculators,** worked out on the device: what inflation does to a sum, compounding and SIP growth, and how much a goal needs by its date. The user enters the rates. Any example rate is a labelled illustration, not a forecast.
   - **A "ready to grow" path.** It unlocks once the user's own 1-month buffer exists, and walks through a checklist: buffer in place, goals funded, risk understood, choose a regulated platform yourself. Users invest on a platform of their own choosing. We never link to one, refer to one, or name one.
2. **The covenant is unchanged.** No commissions, referrals or product placement. Growth help is conflict-free, and that is part of the pitch.
3. **Investing is outside the match.** Money moved out of the nominated account to invest counts as a withdrawal: it is never questioned, never claws back a match, and earns nothing. Investment goals stay red in the §2c matrix; we don't track external holdings.
4. **Pilot protection.** Every arm gets the lessons and calculators equally. The "ready to grow" prompts stay off for research participants until after T_3, so moving money out to invest doesn't depress the measured outcome. The registration discloses this, and the statistician confirms it at G-S.
5. **Regulatory gate.** G-L1 must confirm the growth content, calculators and hand-off stay outside SEBI's investment-adviser and research-analyst rules, and comply with any rules on associating with unregistered entities **[assumption — verify]**. The new "Growing money" row in the §2c matrix sets the boundary.
6. **Build.** This adds about 1 build week, mainly the calculators and the ready-to-grow flow, plus counsel review of the growth lessons. That is about ₹3 lakh, covered by the 20% contingency. The named team's Phase 1 estimate must include it (G0 condition 5).

**Amendment 2026-12-21 (all-in-one vision).** The founder's long-term vision: Finance 101 becomes each user's all-in-one personal-finance app. It will bring together:
- every bank balance in one place;
- expenses;
- investments, shown read-only;
- a future stability (wellness) rating with ways to raise it;
- goals with timelines and an on-track view;
- plain-language guidance, so users don't have to piece it together from the internet.

Decisions:
1. **Savings is the wedge.** Phases 0–3 are unchanged: an employer-first launch with goals, the match and the growth help, all tested by the pilot. The all-in-one platform is **Phase 4**, built only after Phase 3 says Go.
2. **Data comes through the Account Aggregator (AA) network via a regulated partner,** with the user's consent. Only regulated financial-information users can receive AA data **[assumption — verify]**. No SMS reading and no screen scraping. A licence of our own (for example SEBI investment-adviser registration) is a later option, not decided.
3. **The future stability rating is a transparent wellness score from 0 to 100.** Its formula is published. Inputs: months of emergency cover, savings rate, debt-to-income, goal progress and protection basics. The weights are 30 emergency cover, 20 savings rate, 20 debt-to-income, 20 goal progress and 10 protection basics (founder, 2026-12-22). The first month of cover earns the most points, and missing data never raises the score. G-L1 must still sign off. Ways to raise it are generic. It is never called or presented as a credit score, and it carries no product recommendations. Personalised investment actions stay red in the §2c matrix.
4. **Investments are a read-only display of the user's own holdings** from AA data. Showing holdings isn't advice, but naming, ranking or recommending stays red. G-L1 must confirm this before Phase 4 **[assumption — verify]**.
5. **Goal timelines and the on-track view come forward into the MVP.** Each goal may have a target date. The app shows "on track", "behind" or "ahead" from the user's own saving rate, in the app only, with no alerts (§3 item 2). This is arithmetic on the user's own inputs, so it is green.
6. **Covenant unchanged.** No data sales, no commissions, no ads. The platform is paid for by employer fees and, from Phase 4, an optional consumer subscription (the paid tier from ES §8).
7. **AA for pilot verification: decided, yes (founder, 2026-12-21).** Verified AA balances replace statement uploads for consenting pilot users, which would remove most of the forgery risk. It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned, and statement upload stays available to anyone who doesn't consent to AA. Only the evidence source changes, not the match rule. The partner, consent-flow and privacy work this adds to Phases 0–1 is not yet estimated.
8. **Phase 4 gates.** Phase 4 needs all of these:
   - an AA partner contract and regulatory opinion;
   - a DPIA for aggregated data;
   - a security uplift: re-run the VAPT and review encryption scope;
   - pricing for the consumer tier;
   - G-L1 sign-off on investment display and the wellness score.
   Phase 4 has no fixed scope or budget in this plan.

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

The build is planned at 14 weeks: 10 build weeks, then 2 weeks of final VAPT, then 2 weeks of remediation and retest. Final ethics approval and the payroll dry runs depend on vendors and run alongside the VAPT and retest (weeks 12–15). Store submission comes only after the retest passes (weeks 15–16). Enrolment waits for the full Phase 1 exit below, however long that takes. It assumes 3 engineers and a half-time designer. The 14 weeks are an estimate, to be replaced by the named team's person-loaded schedule (G0 condition 5). Critical items are marked \*.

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
| \*Store submission of the retested release candidate; incident tabletop | 15–16 | Retest | S | process, vendor | Store review delay |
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

The efficacy rule is in §2f. The table below is applied top to bottom, and the first row that matches decides; every combination of results matches exactly one row (amended 2026-12-21 after the product-docs review).

| Outcome | Decision |
|---|---|
| **Safety hold** (checked first): any stop event (§2f) is unresolved | No Go and no extension while it is open. Resolve it within 8 weeks, then apply the rest of this table. If it can't be resolved, stop the match model |
| **Go**: the efficacy rule is "Go" (§2f); at least 2 of 3 employers sign renewals or expansions at or above the minimum ACV (§2e); measured gross margin is at least 60% at the renewal price, counting only automation already built; no stop event is unresolved | Raise the next round; run the post-results sales cycle (§2e); automate review triage and match files |
| **Inconclusive**: the efficacy rule is "Inconclusive", and at least 2 renewals are at the minimum ACV | One extension only. A second registered cohort runs at the renewing employers under the same rule, with the sample size fixed in advance by the statistician. No efficacy claims are made meanwhile. If it is still inconclusive, treat the effect as not shown: sell the operational product without efficacy claims or stop, and the founders decide |
| **Margin hold** (confirmed by the founder 2026-12-22): the efficacy rule is "Go" and at least 2 renewals are at the minimum ACV, but measured gross margin is below 60% | Don't raise on these results yet. **With at least 12 months of runway:** spend up to 2 quarters cutting cost to serve (review automation first), and quote new prospects a higher price during the hold to test it; then re-measure. At 60% or more, Go. Below 60% after 2 quarters, the founders choose between a price rise and stopping, using the price-test evidence. **With less than 12 months of runway:** no hold; the founders make that choice at once, because a 2-quarter hold could itself trigger the 6-month runway stop (risk 9) |
| **Effect ruled out**; or fewer than 2 renewals at the minimum ACV, whatever the efficacy result; or G0 failed | Stop the match model. Test the paid consumer tier (ES §8) only if retention supports it; otherwise stop |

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

The high-water mark only rises within a programme year. At each annual renewal, H resets to the adjusted balance at the last accepted cutoff of the previous programme year (multi-goal amendment). Growth from there to the new year's first cutoff therefore earns a match as normal, so someone who spent a goal's money can earn again on new saving. This re-rewards at most one year's growth once, and the per-cycle cap still bounds the cost. The 3-cycle pilot falls inside one programme year, so it is unaffected. Money that was withdrawn and put back can never earn twice. Withdrawals are never questioned, never reverse an earned award, and never lower H. Growth above the cap in one cycle is not carried forward to later cycles, which keeps the employer's cost predictable. Carry-forward is an option the founders can add later.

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
| G-L1 Regulatory | Whether goal-based savings coaching that touches no securities falls outside SEBI's adviser rules **[assumption — verify]**; every amber item in the matrix below; the RBI position on UPI hand-off, account checks, payouts and the participant-funding mechanism; no issue under gaming law (S5), lottery, prize-chit or deposit laws; nudges against the 2023 dark-patterns guidelines; permitted marketing claims | No-advice warranty; schedule of permitted claims; funding-mechanism clause | Locked copy library | — |
| G-L2 Tax and employment | For each route: the tax character and TDS of match, starter and participation payments under the law in force for the pilot year **[assumption — verify]**; whether they count as wages for PF, gratuity or bonus, and the on-cost rate; whether an earned award is owed compensation, and so whether it may ever lapse; alternate-account and final-settlement treatment; whether tenure-based eligibility, randomisation and arm-specific payments are lawful; conditionality on saving; overpayment recovery; record keeping; GST on our fee and TDS on our invoices | On-cost inside the budget; gross promise; clauses for leavers, corrections, recovery and unpayable awards | Gross amount; expected net only from payroll | State-machine fields; narration; timing |
| G-L3 Privacy | The applicable framework: the DPDP Act and Rules as in force, and the IT Act and SPDI Rules to the extent they still apply **[assumption — verify]**; the basis for processing employee data, including consent given in an employment setting; the role table below; third-party data in statements; consent and notice texts; the retention schedule (§2d); vendors processing outside India; research data and pseudonymous records treated as personal data; incident duties and timelines **[assumption — verify]**; 18+ gating; the tester protocol (by W4) | DPA roles for each purpose; incident information-sharing; payroll-file and beneficiary-record deletion | Consent screens; deletion jobs; masking | Minimal file contents; beneficiary deactivation |

**SEBI coaching matrix (draft for G-L1).** In the MVP, no free text reaches any model (ES §8).

| Use case | Green | Amber | Red |
|---|---|---|---|
| Fund target | Arithmetic on costs the user picks; "guides often suggest 3–6 months" | A target based on the user's situation | Any product link |
| Goal types | Any user-named cash savings goal (phone, fees, travel, festival, wedding); "many people build a 1-month buffer first" | Suggesting an order across the user's own goals from their inputs | Investment, insurance or loan goals; any product or scheme named for a goal |
| Investment display (vision amendment) | From Phase 4 only: a read-only view of the user's own holdings from AA data, with factual labels | Summaries such as "x% of your investments are in equity" | Naming, ranking or recommending a holding, fund or platform; buy or sell suggestions |
| Wellness score (vision amendment) | A published formula; generic ways to raise it (build cover, cut high-cost debt, fund goals) | Weighting the score from the user's own risk data | Calling it a credit score; any product recommendation tied to the score |
| Growing money (growth amendment) | Factual lessons on inflation, interest, compounding, FDs, RDs, mutual funds and SIPs; calculators that use the rates the user enters; generic category explainers; "use a SEBI-registered platform or adviser of your choice" and how to check registration | Example return rates shown as labelled illustrations; suggesting how much to invest based on the user's own data | Naming or ranking any fund, bank, platform or scheme; recommending an allocation; links, referrals or commissions; tracking external investments before Phase 4 (see the Investment display row) |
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
2. **Goal jars:** an Emergency jar is created by default; the user can add other cash savings goals, each with a name, target amount and optional target date, and no photo. A goal with a date shows "on track", "behind" or "ahead" from the user's own recent saving, in the app only and never as an alert (vision amendment). The user allocates the nominated account's balance across jars (user-declared; unallocated money is shown as such). For the Emergency jar, essential costs come from presets and targets for 1 and 3 months are worked out on the device. The coach suggests a 1-month buffer before other goals but never blocks them. Marking a goal as reached after spending its money is celebrated and never affects matches already earned. The payday (P_k) is the employer's payroll date, fixed at onboarding; the user can't change it. The user picks their plan amount from presets and may choose a reminder day and time (amended 2026-12-21).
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
8. **Lessons and coach:** 8–12 reviewed 2-minute lessons in English and Hinglish, plus the growth lessons (growth amendment).
8a. **Grow your money (growth amendment):** inflation, compounding/SIP and goal-date calculators worked out on the device, using rates the user enters; a "ready to grow" checklist that unlocks after the user's 1-month buffer (held back for research participants until after T_3); no product names, links or referrals.
8b. **Coach:** The coach is scripted flows with fixed buttons, sends at most 3 nudges a week and respects quiet hours.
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
| 15 | Growth content read as advice, or users move their buffer into risky investments and blame us for losses | M | H | §2c Growing money row; buffer-first unlock; G-L1 review; neutral copy | Any red item found live: remove within 24 hours; review the copy |
| 16 | Phase 4 aggregation multiplies privacy and breach impact, or the AA partner terms change | M | Critical | DPIA; security uplift; AA via a regulated partner only; covenant | Phase 4 gate fails: stay on the wedge product |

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
| Goals (multi-goal amendment) | One nominated account with many user-named goal jars; an Emergency jar by default with a 1-month-buffer suggestion; goal spending celebrated | New, approved 2026-12-21 | The product builds savings for every goal, not only an emergency fund |
| Match scope | All goals, through total account growth above H, same ₹500 cap per cycle | New, approved 2026-12-21 | The employer funds saving, not purchases; allocation can't be verified per goal |
| All-in-one vision | The destination is an all-in-one app (aggregated balances, expenses, read-only investments, wellness score, goal timelines). Savings is the wedge; the platform is Phase 4 after Go; data via a regulated AA partner; goal timelines with on-track view in the MVP | New, approved 2026-12-21 | The founder's long-term product vision |
| AA for pilot verification | Yes, for consenting pilot users, if a partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V test; statement upload is the fallback | Decided 2026-12-21; was an undecided option | Removes most of the statement-forgery risk |
| Margin hold | Keep the 60% margin bar and the hold of up to 2 quarters; start it only with at least 12 months of runway; test a higher price with new prospects during the hold | Confirmed 2026-12-22; was a proposed default | A hold must not run the company into the 6-month runway stop |
| Wellness score formula | Weights 30/20/20/20/10; emergency cover earns 15 points at 1 month, 25 at 3 and 30 at 6; no total until cover, savings and debt are known; other missing parts score 0 | Decided 2026-12-22, subject to G-L1 | Rewards the first milestone; leaving data out can't raise the score |
| Growing money | Teach (growth lessons), tools (calculators that use the user's own rates) and a ready-to-grow hand-off, all in the MVP; no advice, product names, links or commissions; covenant unchanged; hand-off prompts held back in the pilot until after T_3 | New, approved 2026-12-21 | Users should grow their money, not only hold it, without conflicts |
| High-water reset | At each programme-year renewal, H resets to the adjusted balance at the previous year's last accepted cutoff | New, approved 2026-12-21 | Otherwise spending one goal blocks matches on the next |
| Ineligible invitees | New: a polite decline and a consumer waiting list; no free app in the MVP | New, approved 2026-12-21 | The free app was unscoped and uncosted (R2 #11) |
