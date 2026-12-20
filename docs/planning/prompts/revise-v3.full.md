You are the PLANNER, revising your plan v2 into **plan v3** after Sol's second review (both below). Same rules as before:
this is a standalone personal venture with no repo code and no link to GiftBrandz (ignore any GiftBrandz context in the
shared instructions); cite plan sections; tag own-knowledge claims **[assumption — verify]**; no invented statute sections,
prices or partner names. Print the full plan v3, not a diff. Target 7,000–9,000 words. Cut repetition rather than content.
Start with a short "Changes from v2" paragraph that maps each change to Sol R2 #n.

The founder accepted all 12 v2 defaults on 2026-12-20. Where this triage changes one, mark it in §6 as **CHANGED — needs
founder re-approval** with a one-line reason. Leave the others as accepted.

## Orchestrator triage of Sol's round-2 findings (binding)

ACCEPT and fix in v3:

- **R2 #1 Decision rules.** Make the Phase 3 outcomes mutually exclusive and give one controlling estimand (B − A, ITT, T_3
  outcome). Default rule, for the statistician to confirm:
  - **Go:** the lower 95% CI bound is above 0 AND the point estimate is at least 7 ITT points.
  - **Effect ruled out:** the upper 95% CI bound is below 7 ITT points.
  - **Inconclusive:** anything else. Specify what inconclusive leads to (one extension at most, or stop).
  Specify exactly when the Lee-bound rule replaces the ordinary CI and which bound it uses. Use the same rule in §1 Phase 3
  and §2f. Recompute power for this rule and show the arithmetic.

- **R2 #2 Waitlist bias.** Remove the conditional 3-cycle waitlist. Replace it with a **fixed participation payment** made
  to every arm-A participant after T_3, whatever they saved, so arm A has no reason to delay saving. Put the amount and timing
  in the registration and the consent. Ask the statistician and ethics reviewer whether to pay every arm the same
  participation payment as well, and what the trade-off is. Record this in §6 as CHANGED. Remove anticipation-bias text that
  no longer applies, and update §5 risk 10.

- **R2 #3 Secured participant money.** G0 must require a counsel-approved funding mechanism, agreed before enrolment, that
  secures all match, starter, participation-payment, tax and on-cost obligations without the money passing through the
  company. Examples: an employer-controlled ring-fenced budget, prepayment to an authorised party, or another mechanism
  approved at G-L1/G-L2. Say what happens to earned amounts when someone leaves.

- **R2 #4 One route for efficacy.** Every employer counted toward the efficacy sample uses the same route, A2. A1 is for
  operational pilots only: its data supports operational learning, not the efficacy claim. If A2 fails its gates, the efficacy
  study cannot run as designed: say what then happens (an operations-only pilot, or a redesign). An operations-only signed
  employer does not count toward the 3 efficacy pilots at G0.

- **R2 #5 Double-matching.** Replace the cycle formula with a **high-water-mark rule**. A participant's cumulative
  entitlement is based on the highest adjusted balance already rewarded, so money that was withdrawn and redeposited cannot
  earn a second match. Adjusted balance means balance minus cumulative identified employer credits. Give worked examples for:
  - a first deposit;
  - withdrawal then rebuild (the R2 #5 example);
  - late evidence;
  - an employer-credit reversal;
  - tax withholding;
  - an account change.
  Withdrawals are still never questioned and never claw back an award already earned. G-V must test this exact rule.
  Check how it interacts with the primary T_3 outcome.

- **R2 #6 Power and enrolment.** Replace the fixed 560-per-employer quota with a **total invitation requirement plus a
  per-employer minimum**. Propose numbers and justify them. Add a recruitment buffer of at least 15% over the computed need,
  and plan for a 4th same-route employer on reserve. At G-S the statistician runs a simulation using Phase 0 headcounts and
  conversion data. Contracts commit to HR-verified, tenure-eligible headcounts as well as invitations. Show how this changes
  the ICP pressure towards firms of about 1,100+ staff. Record this in §6 as CHANGED.

- **R2 #7 Calendar and runway.** Rebase Phase 0 into fast, base and delayed signature scenarios.
  - Non-binding commercial discovery and security-pack review may run before G-P. Fixed offers and signatures still may not.
  - Fund Phase 0 through the delayed G0 date, extension included, and restate the Phase 0 budget.
  - After the pilot, model a complete sales and security cycle instead of relying on a pipeline started during the pilot.
  - Update the monthly cash model.

- **R2 #8 Economics.** Build an employer-count P&L. It must show:
  - the fixed-cost ramp: which hires happen at which employer counts;
  - support and implementation staffing;
  - churn replacement and sales cost;
  - collections timing;
  - explicit pilot subsidies, with the full direct cost of 3 pilots in Phase 2 burn.
  State break-even as the employer count at which the ramped cost is covered, and show the arithmetic. Re-evaluate the
  ₹15 lakh minimum ACV and mark it CHANGED in §6 only if the model moves it. If it stays, say why. The G0 cash figure must
  follow from the new cash model.

- **R2 #9 Privacy map.** Before any real statement is collected, an **interim privacy and security protocol for the G-V tester
  panel** must be approved: notice, consent, redaction, retention, deletion. Extend the data-flow map to cover:
  - statement counterparties (third-party data) and redaction;
  - tester data;
  - name matching and any verification vendor;
  - the A2 beneficiary-setup transfer of account number and IFSC to employer finance, and bank-side retention;
  - account changes and beneficiary deactivation;
  - recovery-form statements;
  - transaction-reference hashes, audit logs and backups.
  Treat pseudonymous records as personal data unless counsel concludes otherwise; remove the overconfident "unlinked" claim.
  G-L3 must address the DPDP Act and Rules, the IT Act / SPDI rules as they continue to apply, the basis for processing
  employee data, and third-party data (**[assumption — verify]** for the current status of each). Note that a UPI test
  credit *from* a VPA does not prove that payments *to* it land in the nominated account. The G-V harness must settle this
  and specify the binding test.

- **R2 #10 Payment states.** Write one formal current-state model:
  - mutually exclusive outstanding and terminal states;
  - signed correction entries, with no double count of a voided original and its replacement;
  - a reconciliation invariant per route that includes lapsed, reversed and retry states.
  An earned award must not lapse unless G-L2 explicitly approves it. Otherwise provide an alternate verified account,
  final settlement or another counsel-approved route. Show the expected net only when payroll supplies an authoritative
  figure; otherwise show the gross amount with a tax caveat. Update that §6 row's wording if needed.

- **R2 #11 Phase 1 sequencing.** Before G0, obtain:
  - an ethics pre-review of the final protocol;
  - an app-store finance-policy feasibility check.
  Phase 1 order is: code freeze → final VAPT → remediation and retest (explicit time reserved) → store submission. Say the
  12-week build is an estimate to be redone, with a person-loaded schedule, once the named engineers are known. **Remove the
  free-app promise for ineligible invitees**: they get a polite decline and a waitlist for a later consumer launch.

- **R2 #12 Minor fixes.**
  - Phase 0 is "no production build" (test harnesses are allowed).
  - Separate the Phase 0 pricing gate from the pre-enrolment VAPT gate in the status line.
  - The stopping rule fires on unauthorised disclosure, or on access by employer staff outside authorised payroll roles.
  - Rename the payout routes so they can't be confused with the arms A/B/C. Use **P-Slip** (payslip line, was A1),
    **P-Bank** (employer bank transfer, was A2) and **P-Provider** (authorised payout provider, was B), consistently
    throughout.

Keep from v2: phases and gates, the covenant (quoted exactly), the scripted coach, B vs A as the primary contrast, C as
secondary, the forgery test thresholds, the procurement pack, the sources appendix (carry it forward; no new web claims),
and the risk register (updated).

End with §6 Founder decisions as a table: Decision | v3 default | Status (Accepted 2026-12-20 / CHANGED — needs
re-approval) | Reason if changed.

# PLAN v2 (yours)
# Plan v2: employer-sponsored emergency-fund coach (India)

**Basis.** This plan draws on the exploration summary of 2026-12-19 (cited as ES §n), plan v1 (v1 §n), Sol's review of v1 (Sol #n) and the orchestrator's binding triage. I made no web checks. The orchestrator verified the six sources in §2g on 2026-12-19. Every other outside claim is tagged **[assumption — verify]** or listed in §2g with an owner and a recheck trigger. All money figures are modelling assumptions.

**Status.** Founder decisions in §6 accepted on 2026-12-20. Planning is incomplete on purpose. Signed legal, tax, employment and privacy opinions, the evidence test and the VAPT report cannot exist before Phase 0 runs. Each is a dated gate in §1, with acceptance criteria in §2c. No price is fixed and no contract is signed until those gates close (Sol #1).

**Changes from v1.** Route choice is now a gate, with A2 as the default (Sol #2, #7). The match rewards net new funds (#3). The primary contrast is B against A (#4). Power, minimum invitations, observation windows and the waitlist are now specified (#5, #6). The plan adds a minimum contract value and a monthly cash model (#8, #11). The procurement pack is drafted (#9). Phase 1 starts when the team is staffed (#10). The covenant is quoted exactly (#12).

## 1. Phases and exit criteria

Owner types:
- **process:** founders, ops and sales.
- **code:** our engineering.
- **infra:** cloud setup we configure.
- **vendor:** advisers, employer payroll, banks, UPI apps, app stores, the VAPT firm and the ethics committee.

The company does not control vendor steps. For those, the plan sets deadlines and fallback branches.

### Phase 0: gates and demand test (target 24 weeks, no product code)

| # | Step | Why | Risk | Effort | Owner |
|---|---|---|---|---|---|
| 0.1 | Board policy adopting the covenant word for word: "Revenue comes only from transparent employer or consumer service fees. We never sell user data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission." It can change only by a recorded founder resolution | Blocks drift towards referral fees | Low | S | process |
| 0.2 | ICP: tech or services firms big enough to meet the §2f invitation minimum, with monthly payroll, a fixed input cut-off and a named benefits owner. About 40 targets to reach 20 qualified pitches | Fixed denominator for G0 | Few warm introductions | S | process |
| 0.3 | Engage advisers in week 1 for the opinion gates (§2c) | Opinions must come before pricing | Slow or adverse opinions | M | vendor |
| 0.4 | Throwaway UPI harness on a tester panel: Android intent, iOS hand-off, account+IFSC destination, self-transfer, statement download | Habit loop; binding the destination | Intents to personal VPAs blocked **[assumption — verify]** | S | code |
| 0.5 | Adversarial evidence test (§2b) | Gate G-V | No method passes | M | process, vendor |
| 0.6 | Payroll workshops with at least 3 prospects' payroll and finance teams: beneficiary set-up, narration, timing against cut-off, payslip treatment | Gate G-R needs real payroll answers | Prospects decline the time | M | process, vendor |
| 0.7 | 20–30 discovery interviews: second-account ownership, banks and apps used, saving amounts, statement comfort, baseline saving rate | Power inputs; test matrix; exclusion rate | Skewed sample | M | process |
| 0.8 | Statistician reviews §2f; an ethics committee agrees to review | Gate G-S | Availability | S | vendor |
| 0.9 | Fix prices and the order form, MSA and DPA templates; finish pack v1 (§2d) and the pitch kit | Gate G-P | Price rejected | M | process |
| 0.10 | Qualified pitches and signatures. A pitch is qualified when a budget-holding benefits lead sees the fixed price, the match and privacy terms, and an order form | Demand gate (ES §8) | Long cycles | L | process |
| 0.11 | Raise funds to meet the G0 cash test. Line up named engineers or contractors with offers conditional on G0 | Phase 1 can start as soon as the team is staffed | Raise slips | M | process |

**Gates.** Weeks are counted from the start of Phase 0. If a gate is late, pricing and signatures wait; the gate's criteria never relax.

| Gate | Due | Closes when | If it fails |
|---|---|---|---|
| G-L1 Regulatory | W10 | The written opinion meets the §2c criteria | Redesign the affected flows; re-gate |
| G-L2 Tax and employment | W10 | Route-specific opinion meets §2c | No approved route means no contracts |
| G-L3 Privacy | W10 | Purpose-by-purpose role analysis and DPA template approved | Fix the data flows; re-gate |
| G-V Verification | W10 | One evidence method passes the §2b threshold | No cash conditioned on evidence and no "verified" claims. Founders choose between a flat employer contribution, waiting for Account Aggregator access through a regulated partner, or stopping |
| G-R Route | W11 | After G-L2, G-L3, 0.4 and 0.6, one route is approved by tax, privacy and at least 3 prospect payroll teams | Fall back to A1 with the limits in §2a |
| G-S Statistics and ethics | W12 | Statistician signs off; committee agrees to review | Fix the design |
| G-P Pricing | W12 | Prices and templates reflect the G-L, G-R and G-V outputs | No qualified pitches until fixed |

**Exit (G0, target week 24).** All four conditions must hold:
1. Three pilots are signed. Each fee has cleared and is non-cancellable except for a launch failure on our side, as specified.
2. Each order form commits:
   - its minimum invitations (§2f) and randomisation;
   - approved employer budgets for match, starter, waitlist and payroll on-cost;
   - payroll dry-run terms and the G-R route.
3. All Phase 0 gates are closed.
4. Unrestricted cash in the bank covers build, pilot, contingency and one full post-pilot sales cycle (§2e). Pilot fees don't count towards this.

One 4-week extension is agreed in advance, for the case where two pilots are signed and a third has a dated decision. The bar stays at three. Nothing is spent on Phase 1 on the strength of two contracts.

### Critical path and Phase 1 work breakdown

The critical path runs:
1. Advisers engaged (W1).
2. Opinions (W10).
3. Route gate (W11).
4. Pricing (W12).
5. Signatures (W12–24).
6. G0.
7. The named team starts (target within 4 weeks).
8. Build.
9. Payroll dry runs.
10. VAPT fixes, store approval and ethics approval.
11. Enrolment.

Phase 1 starts when the team is staffed. It runs 10 build weeks plus 2 hardening weeks, with 3 engineers and a half-time designer. Critical items are marked \*.

| Package | Wks | Depends on | Effort | Owner | Risk |
|---|---|---|---|---|---|
| \*Identity, consents, device binding, recovery | 1–4 | G-L3 texts | M | code | Recovery edge cases |
| \*Nomination, destination binding, payday nudge, UPI hand-off | 2–5 | 0.4 | M | code | App variance |
| \*Evidence capture, review console, global dedupe, retention jobs | 3–7 | G-V | L | code | Review usability |
| \*Cycle engine, award rules, route state machine, ledger | 4–8 | G-R, G-L2 | L | code | Ledger errors |
| \*Randomisation service with concealed allocation | 5–7 | G-S | S | code | Low |
| \*Match and status files; portal with two roles and MFA | 6–9 | Ledger | M | code | Scope |
| Lessons and scripts; counsel copy review | 1–10 | G-L1 | M | process, vendor | Review delay |
| Monthly payday streak and progress screens | 7–9 | Cycle engine | S | code | Low |
| Hosting, KMS, backups, restore test | 1–3, 11 | — | S | infra | Low |
| \*Payroll dry run per employer using fake data | 9–10 | Files | S | process, vendor | Cut-off mismatch |
| \*VAPT (weeks 9–10), fixes (11–12), store submission (10), incident tabletop | 9–12 | Build | M | vendor, code | Late findings |

The goal photo, OCR and the unsponsored cohort are removed. The weekly streak is replaced by a monthly payday streak, which suits this monthly-paid segment.

**Phase 1 exit.** All of the following are done:
- The §3 flows pass acceptance testing with fake data.
- No high or critical VAPT finding is open.
- Counsel has signed off all copy.
- Each employer has completed a dry run of its route's state machine.
- Ethics approval is granted and the pre-registration is public.
- The stores have approved the app.
- Support, recovery and incident runbooks have been rehearsed.

### Phase 2: pilot run (about 18 weeks, plus 3 waitlist cycles)

| # | Step | Why | Risk | Effort | Owner |
|---|---|---|---|---|---|
| 2.1 | 14-day enrolment window (§2f), with a generic HR invite to all eligible staff. Randomise after baseline evidence is accepted | Builds the cohort | Low enrolment | M | process, vendor |
| 2.2 | Run three cycles (§2a) | This is the pilot | Missed payroll cut-off | L | process, vendor |
| 2.3 | Safety and operations review after cycle 1, with no look at efficacy | Applies the stopping rules | Low | S | process |
| 2.4 | Support, recovery and disputes | Trust | Volume | M | process |
| 2.5 | From week 4, pitch new employers on operational evidence at the fixed post-pilot price | Sales cycles run 3–6 months | Founder time | L | process |
| 2.6 | Measure cost to serve: review minutes, tickets, employer admin hours | Economics | — | S | process |
| 2.7 | Cycle-3 measurement, registered analysis, reports, renewal negotiation | Evidence and revenue | Evidence non-submission | M | process |
| 2.8 | Arm A's waitlist cycles, funded as the order form says | Keeps the promise to arm A | Employer default | S | process, vendor |

**Phase 2 exit.** Data is locked, the registered analysis is done and reports are delivered. Renewal decisions are recorded with their contract values. Gross margin is computed from measured cost to serve, and waitlist payments are scheduled.

### Phase 3: decide

| Outcome | Decision |
|---|---|
| **Go**, when all of these hold: the 95% CI for B − A is above zero (§2f); at least 2 of 3 employers sign renewals or expansions at or above the minimum ACV (§2e); measured gross margin is at least 60% at the renewal price, counting only automation already built; at least 6 employers are at proposal stage and 2 in security review; no stop event is unresolved | Raise the next round; hire sales; automate review triage and match files |
| **Inconclusive:** the CI includes zero, its upper bound reaches the minimum worthwhile effect, and at least 2 renewals are at the minimum ACV | Extend with the renewing employers; make no efficacy claims |
| **Effect ruled out**, fewer than 2 renewals at the minimum ACV, or G0 failed | Stop the match model. Test the paid consumer tier (ES §8) only if retention supports it; otherwise stop |

**Timing.** A sales cycle takes 3–6 months to signature, plus 4–8 weeks of security review (v1 §2d). A pipeline started in month 12 can therefore produce new contracts in about months 16–20. Ten paying employers is a financing milestone, roughly 12–18 months after results **[assumption — verify]**. It is not break-even (§2e).

## 2. Required planning outputs

### 2a. Money flow, routes and payroll state machines

**Parties:**
- the employee, their banks and their UPI app;
- us, the app operator, who never holds money;
- employer HR, as programme owner;
- employer payroll and finance, as approver and payer;
- an authorised payout provider, in Route B only.

**Flow (every route).**
1. Plan rules are versioned in the order form.
2. The employee enrols: work email, employee ID, separate consents and the experience self-attestation.
3. The employee nominates a savings account in their own name that is not the salary account. We check it by name match.
4. Baseline evidence, then randomisation.
5. On payday the employee moves money in their own UPI app.
6. After each cutoff the employee submits evidence and we compute the award (§2b).
7. Payroll approves the file and the employer pays.
8. Payroll sends status back, we reconcile, and we report in aggregate.

Employer money never enters our accounts, and we never see a PIN or OTP. G-L1 must confirm whether each route needs any RBI authorisation **[assumption — verify]**.

**Routes.**
- **A2, the research default.** The employer makes a bulk transfer into the nominated account with a fixed narration (programme code plus cycle). That makes employer credits identifiable on the statement, so they can be excluded. The cost is that employer finance holds participants' account details. That needs consent, privacy approval and the §2d file controls.
- **A1, fallback only.** The match is a gross payslip line, paid inside net salary to the salary account. Once moved into the fund it can't be told apart from the employee's money. So under A1 the award is computed on fund growth from any source, and no result may be called employee-funded.
- **B, out of the MVP.** An authorised provider pays from an account the employer owns and prefunds **[assumption — verify]**.

The primary analysis uses one route only. Participants at an employer on a different route are analysed separately. They are pooled only if the statistician approves a stratified analysis before registration.

**Event timing.** P is payday and C is the payroll input cut-off. Both are fixed per employer at onboarding.

| Event | When |
|---|---|
| Cutoff T_k (balance snapshot) | P_k + 7 days |
| Evidence due | T_k + 5. Late evidence is accepted until T_{k+1}; its award is paid a cycle later and flagged |
| Review and award | By T_k + 10 |
| File approved | Before C_{k+1}; otherwise it rolls to the next run |
| Paid | P_{k+1}, or P_{k+2} if rolled. The award stays dated to cycle k |
| Status and reconciliation | P_{k+1} + 3 business days |

**Award states (every route).**
- `computed` → `held` (evidence flag, leaver check or account-change hold) → `awarded` (gross amount and rule version fixed) → `in_file` (file ID and hash) → `approved` or `rejected`.
- A correction marks the original line `voided` and issues a `corrected` line that references it.
- Withheld lines carry a reason code.

**Payment states by route.**

| A1: payslip line | A2: bulk transfer | B: provider (later) |
|---|---|---|
| `approved` → `in_run` (run ID) → `run_finalised` (gross line on payslip; employer reports on-cost in aggregate) → `settled_in_net_pay` (employer confirms the run paid; there is no separate payment reference for the line) | `approved` → `payslip_recorded` (gross line for TDS, per G-L2) → `transfer_initiated` (batch and line reference) → `pending` → `credited`, `failed` or `returned` → `retry` (once) → `lapsed` after two failures, with the money back in the budget and the employee told | `approved` → `requested` (idempotency key = file ID + line ID) → `accepted` → `processing` → `credited`, `failed`, `returned` or `reversed`, by webhook |
| A missed cut-off moves the line to the next run. A leaver's line goes to final settlement. Corrections are negative lines in a later run | An overpayment after credit opens a `recovery_case`, handled as G-L2 allows | As A2 |

For every file, this must hold: approved = settled or credited + pending + failed + returned + withheld + voided. Any gap blocks the next file.

The app promises the gross amount ("₹X from your employer, before tax") and shows the expected net, worked out by the method G-L2 approves.

**Edge cases:**
- **Duplicates:** at most one line per employee, cycle and award type, in an append-only ledger.
- **Leavers:** no awards for cycles closing after the last working day. The account continues free (ES §7), and the employer link is removed 90 days later.
- **Disputes:** answered in-app within 5 business days. We own calculation disputes, payroll owns payment execution, and banks own UPI failures.

### 2b. Verification and reward basis

**What is rewarded: net new funds (NNF).** For each cycle k:
- NNF_k = closing balance at T_k − opening balance − employer credits identified in the cycle.
- The opening balance is the balance at T_{k−1}, or the baseline for cycle 1.
- Match_k = min(cap, 50% × max(0, NNF_k)).

Transfers earn nothing in themselves, so money moved in and out within a cycle earns nothing. A withdrawal never reverses an earned match and is never questioned. It does reduce that cycle's growth, and the app says so plainly. Rebuilding after a drawdown earns a match again.

That leaves cross-cycle cycling, where someone moves money in, takes it out next cycle and puts it back. The monthly cap limits what this can earn. It cannot inflate the primary outcome, because that outcome is the balance held at T_3. Moving savings over from another of the user's own accounts also counts as growth. The registration therefore describes the outcome as money held in the labelled fund, not as total household saving.

**Binding the destination.** Where the user's UPI app supports paying to an account number and IFSC **[assumption — verify]**, the UPI destination is built from the verified account details. Otherwise a VPA the user enters is bound only once a test credit from it appears, with matching reference and amount, on the nominated account's bank-generated statement. Changing the account or the VPA restarts verification and starts a 7-day hold.

**Evidence standard.** A bank-generated statement, preferably a downloaded PDF. It must show:
- a masked account number matching the nominated account;
- the holder's name;
- a date range covering the cutoff;
- the closing balance and the transactions.

Single-line crops are rejected. A later statement can cover a missed cutoff. At T_3 we request one statement running from baseline to T_3 and cross-check it against the earlier submissions.

**Controls:**
- **Global duplicate detection** across all users and employers. It uses file hashes, image fingerprints and keyed hashes of transaction references, and allows one participant per account (a keyed hash of account number and IFSC).
- **Blinding:** reviewers don't see arm labels. Under A2 the employer credits reveal the arm anyway, so blinding is partial, and the report will say so.
- **Validation:** a second reviewer checks flagged items. Seeded submissions with known ground truth are mixed into the queue every month in Phase 2.
- **Retention:** images are kept until 90 days after the cycle's payment or until the research data lock, whichever is later, then deleted. Extracted values and keyed hashes stay with the ledger.

**G-V adversarial test.**
- **Coverage:** the bank, UPI app and OS combinations behind at least 80% of the nominated accounts in the discovery interviews.
- **Attacks:**
  - edited amounts, balances and dates in images and PDFs;
  - statements built from templates;
  - replays, by the same user and by different users;
  - evidence from an account other than the nominated one, including accounts with the same last four digits;
  - circular transfers within a cycle and across cycles;
  - two users sharing one account.
- **Effort assumed:** free editing tools and up to 30 minutes per forgery.
- **Volume:** at least 100 forged and 100 genuine submissions, all reviewed blind.
- **Pass:** at most 1 forgery accepted, which puts the one-sided 95% upper bound at about 5%. Genuine rejections must be at most 10%. Review minutes are measured for §2e.
- **Testers** use their own accounts under a written protocol with consent and deletion.

**Automation path (costed in §2e):**
1. Parse bank-generated PDFs.
2. Check digital signatures where banks provide them **[assumption — verify]**.
3. Later, use Account Aggregator data through a regulated partner (ES §6).

### 2c. Opinion gates: acceptance criteria

Each opinion must be written, dated and route-specific. Before G-P, each one must be turned into the requirements below.

| Gate | The opinion must settle | Contract | Product | Payroll |
|---|---|---|---|---|
| G-L1 Regulatory | Whether emergency-fund coaching that touches no securities falls outside SEBI's adviser rules **[assumption — verify]**; every amber item in the matrix below; RBI position on UPI hand-off, account checks and payouts; no issue under gaming law (S5), lottery, prize-chit or deposit laws; nudges against the 2023 dark-patterns guidelines; permitted marketing claims | No advice warranty; schedule of permitted claims | Locked copy library | — |
| G-L2 Tax and employment | For each route: the tax character and TDS of match, starter and waitlist payments under the law in force for the pilot year **[assumption — verify]**; whether the match counts as wages for PF, gratuity or bonus, and the on-cost rate; gross or net wording; whether tenure-based eligibility, randomisation and the waitlist are lawful; making the benefit conditional on saving; overpayment recovery; leavers' final settlement; record keeping; GST on our fee and TDS on our invoices | On-cost inside the budget; gross promise; clauses for leavers, corrections and recovery | Gross amount plus expected net; payslip wording | State-machine fields; narration; timing |
| G-L3 Privacy | The role table below; consent and notice texts; the §2d retention schedule; vendors processing outside India; research data treated as personal data (plan as if no research exemption applies); incident duties and timelines **[assumption — verify]**; 18+ gating | DPA roles for each purpose; incident information-sharing; payroll-file deletion | Consent screens; deletion jobs | Minimal file contents; secure delivery |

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
| Match file and payment | We disclose with consent; the employer is fiduciary for payroll |
| Aggregate reports | Fiduciary, producing suppressed totals |
| Research | Fiduciary, possibly jointly with the reviewing institution |

### 2d. Pre-build procurement pack (draft v0.1)

These pack items are not drafted here: company file, MSA, order form, DPA, sub-processor list, SLA, policies, questionnaire answers, insurance and a certification roadmap (v1 §2c).

**Data-flow map.** Each vendor's processing location must be confirmed from its DPA during Phase 0. Where the table says "India", that is a requirement, not a finding.

| Flow | Data | Destination and location | Protection | Retention |
|---|---|---|---|---|
| App to API | Account data | Our backend, India | TLS, device binding, field encryption | Life of the account; erased within 30 days of deletion |
| Login codes | Phone number and code | SMS gateway, India (DLT registration **[assumption — verify]**) | Code only | Vendor minimum |
| Push | Device token and generic text, with no amounts or names | Google and Apple push services, outside India **[assumption — verify]** | Pseudonymous tokens | Set by the vendor |
| Email | Address and text without amounts | Email vendor, India preferred | DPA | Vendor minimum |
| Crash reports | Device details, scrubbed traces | Vendor, or self-hosted if the vendor is outside India | PII scrubbing | 90 days |
| Support | In-app ticket text | Helpdesk, India preferred | No evidence images | 1 year after closure |
| Evidence | Statements | Our object store, India | Per-object encryption, viewer with no download, watermarks | §2b window |
| Payroll file | Employee ID, name, cycle, award type, gross amount, beneficiary reference | Employer payroll | Controls below | Employer deletes it, per the DPA |
| Reports | Totals, minimum cell size 25 | Programme owner | Suppression enforced in code | Per contract |
| Research data | Pseudonymised data; the linking key is held by a data steward | Separate store, India | No row-level download | The approved period |
| Logs and backups | Pseudonymous IDs, no amounts | India | Separate keys | Logs as below; backups 35 days |

SMS, push and email vendors learn that a person uses the app, and when. To limit this, SMS is used only for login codes and reminder text stays generic.

**Payroll files:**
- The portal generates a file on demand. The link lasts 48 hours, works once per approver and is watermarked. Files are never sent by email.
- Under A2, account details go to the employer once, at beneficiary set-up. Monthly files carry beneficiary references, not account numbers.
- We parse uploaded status files and then delete them.
- The employer deletes downloaded files when the run closes, except records the law requires. The approver confirms this when approving the next file.

**Threat model.**

| Threat | Scenario | Controls | Test |
|---|---|---|---|
| Account takeover | SIM swap, then changing the nominated account to divert A2 payouts | Device binding. An account change needs name-matched re-verification, a 7-day hold, and notice to the old device and email | Recovery drill; VAPT |
| Forged or replayed evidence | Edited or shared statements | §2b controls; monthly cap | G-V; seeded items |
| Circular transfers | Money moved in and out around a cutoff | Reward based on net new funds | G-V |
| Shared accounts | Two participants nominate one account | One participant per account hash | G-V |
| Insider misuse | A reviewer copies statements | Two named reviewers; no-download viewer; access logs reviewed weekly | Log audit |
| Employer over-reach | A manager asks for individual data | Contract; portal roles; suppression in code; access report to the employer | Tabletop |
| Payroll file leak | A CSV left on a shared drive | File controls above | Contract audit right |
| Support impersonation | A scammer poses as us | Support only in the app. We never call and never ask for an OTP, PIN or password | Copy review |
| Vendor incident | Push service or helpdesk breached | Minimal content; DPAs | Vendor review |
| Re-identification | Research data linked back to people | Key separation; no free text; small-cell suppression | Ethics review |

**Recovery design.**
- **Lost device, same number:** the user logs in on the new device with a login code. The app is read-only for 72 hours, and the account and VPA can't change for 7 days. The old device and the registered email are told.
- **New number:** the user requests the change from the old device if they still have it. Otherwise they use a web form, verified by a code to the registered email and a fresh statement showing the holder name. The old number is told.
- Payouts keep going to the account already verified. Someone who has taken over the app cannot redirect money without passing the account-change controls.
- Trained ops staff handle recovery from a scripted checklist, never by phone, and every step is logged.

**Incident plan outline.**
- **Severity levels:** 1 is exposure of financial data or wrong payouts. 2 is a breach of the privacy wall or a vendor incident. 3 is availability.
- **Roles:** the technical founder leads the incident; the commercial founder runs communications. The grievance officer, counsel on call and the employer contacts named in each DPA are also involved.
- **Response:** triage within 1 hour, then contain and assess.
- **Notifications:**
  - CERT-In within its window for reportable incidents, which I believe is 6 hours **[assumption — verify]**;
  - the Data Protection Board and affected users as the DPDP Rules require **[assumption — verify]**;
  - employers as each DPA requires, including the employee IDs affected where the employer needs them for its own duties.
- A severity-1 incident pauses matches.
- Run a tabletop exercise before pilot 1 and after major changes. Hold a post-incident review within 10 business days.

**Audit-log specification.**
- **Logged events:**
  - staff and employer logins, and role changes;
  - evidence viewed, accepted or rejected;
  - award computations;
  - file generation, download, approval and upload;
  - report views and exports;
  - consent changes, and account or VPA changes;
  - deletion requests and completions;
  - rule-version changes and allocation reveals.
- **Fields:** event ID, UTC time, the actor's pseudonymous ID and role, action, object type and pseudonymous ID, employer ID, result, request ID, and the hash of the previous event.
- **No direct identifiers:** no names, phone numbers, emails or account numbers. Pseudonymous IDs are linked to people only in the main database. Erasure deletes that link, so the log entries that remain can no longer be tied to a person. This reconciles append-only storage with erasure.
- **Storage:** write-once storage in India, kept for at least 1 year. The CERT-In minimum is 180 days **[assumption — verify]**.
- Each employer gets a monthly report of its own access.

**Backup erasure.** Deleted records leave the backups when those backups expire after 35 days. Any restore replays the deletion log before the system goes live.

### 2e. Economic model and monthly cash model

The match, starter, waitlist payments and on-cost are the employer's money. They never pass through our accounts or appear in our revenue.

**Steady-state employer (after the pilot, no randomisation; all figures assumed).**

| Item | Value |
|---|---|
| Enrolled staff, N | 250 |
| Price | Minimum ACV of ₹15 lakh, covering up to 250 enrolled; ₹200 a month for each extra enrolled employee |
| Direct cost | Per participant, ₹100 a month (manual) or ₹40 (automated), plus ₹20,000 a month of employer service. That gives ₹45,000 or ₹30,000 a month |
| Gross margin | 64% manual; 76% automated |
| Non-payment and churn | 5% of billings; 20% of employers lost each year |
| Contribution per employer | ₹73,750–88,750 a month |
| Fixed cost, F | ₹15 lakh a month up to 10 employers; ₹25 lakh a month at about 30 |
| Break-even | 29–34 employers at ₹15 lakh ACV; 51–73 at ₹10 lakh; 20–23 at ₹20 lakh |
| At 10 employers | ₹7.4–8.9 lakh contribution against ₹15 lakh of fixed cost. This is a financing milestone |
| Employer's total yearly cost | ₹15 lakh ACV + an expected ₹4.5 lakh of match (half of enrolled staff earning ₹300 a month) + on-cost of 0–15% of the match (a placeholder until G-L2) ≈ ₹19.5–20.2 lakh. Up to ₹32.3 lakh if everyone earns the cap |
| Cash timing | Billed quarterly in advance on 30-day terms, with GST on top. TDS that employers deduct from our invoices comes back through tax filings **[assumption — verify]** |

**What ₹15 lakh means.** At this cost base, a minimum ACV of ₹15 lakh keeps break-even near 30 employers. Phase 0 pitches show this post-pilot price alongside the pilot fee. If buyers reject it, the founders decide before G0 whether to cut fixed cost, sell through resellers, or stop.

**Pilot economics.**
- **Fee:** the hypothesis is ₹2 lakh per employer, tested at ₹1.5–3 lakh. Modelled direct cost per pilot is ₹1.5–2.4 lakh, so the pilots buy evidence, not runway.
- **Employer budget ceiling:** ₹1,500 for each arm-A or arm-B participant and ₹2,000 for each arm-C participant, plus on-cost. Enrolment is capped at 250 per employer, which caps the ceiling at ₹4.0 lakh plus on-cost.

**Monthly cash model (base case, ₹ lakh).**

| Months | Stage | Team (FTE) | Burn a month | Stage total | Cumulative after G0 |
|---|---|---|---|---|---|
| 1–6 | Phase 0 | 2 founders, designer 0.5; advisers; tester panel | 5 | 30 | Before G0 |
| 7 | Staffing | Conditional hires start | 8 | 8 | 8 |
| 8–10 | Phase 1 | Adds 3 engineers, content and QA 0.5; VAPT | 12 | 36 | 44 |
| 11–15 | Phase 2 | Founders, 2 engineers, 1 ops, researcher 0.25 | 10 | 50 | 94 |
| 16–21 | Sales cycle; waitlist operations | Adds 1 salesperson | 13 | 78 | 172 |
| — | Contingency, 20% of months 7–21 | | | 34 | 206 |

**G0 cash test.** At least ₹2.06 crore of unrestricted cash at G0, on top of about ₹30 lakh spent before it. That is about ₹2.4 crore in total. Pilot fees and renewals are excluded from the test. Each renewal at the minimum ACV would add ₹3.75 lakh a quarter from about month 16. Refresh this table monthly with actuals.

### 2f. Pre-registered pilot design

**Eligibility:**
- current-employer tenure of 3 years or less (HR-verified);
- self-attested total full-time experience of 3 years or less (ES §8: "0–3 years in");
- age 18+;
- a savings account in the participant's own name that is not the salary account;
- consent, and accepted baseline evidence.

Employers give aggregate eligible headcount by pay band, so take-up can be worked out per band. Invitees who don't qualify get the free app without a match, and the invite says so.

**Arms.** Individual randomisation at A:B:C = 2:2:1, stratified by employer and by 4 self-reported take-home pay bands.
- **A:** the app and payday reminders, plus the waitlist entitlement below.
- **B:** A plus a 50% match on net new funds, capped at ₹500 a cycle. This is the default commercial package.
- **C:** B plus a ₹500 starter in the first payroll after enrolment.

**Allocation.** The independent statistician generates permuted blocks of 5 and 10 within each stratum before enrolment. The app reveals an assignment only after the participant's baseline evidence is accepted, and every reveal is logged. Randomising after baseline means missing baselines can't differ by arm.

**Windows.**
- Enrolment runs for 14 days starting the day after a payday, so every participant sees exactly three paydays.
- The baseline is the balance on bank-generated evidence captured during onboarding.
- Cutoffs T_1, T_2 and T_3 follow the §2a timing. T_1 is the "day 30" measurement and T_3 the "day 90" measurement, about 83–96 days after enrolment.
- T_3 evidence is accepted until T_3 + 14. After that the outcome counts as missing.

**Primary outcome.** Net new funds of at least ₹1,500 from baseline to T_3, excluding identified employer credits. The ₹1,500 threshold is to be confirmed from discovery data before registration.

**Primary analysis:**
- **Contrast:** B against A.
- **Estimand:** the intention-to-treat risk difference.
- **Estimator:** a linear probability model with arm and stratum fixed effects, HC2 robust errors and a 95% CI.
- **Missing data:** missing T_3 evidence counts as not achieved. Sensitivity analyses use Lee bounds and multiple imputation. If B and A submission rates differ by more than 10 points, decisions use the lower Lee bound.

**Secondary outcomes (Holm-adjusted):**
- C against A on the primary outcome;
- any positive net new funds at T_1;
- the amount of net new funds at T_3, winsorised at the 99th percentile.

**Exploratory outcomes:**
- regressivity, through take-up, qualifying contributions and treatment effects by pay band;
- C against B;
- drawdown and rebuild events;
- estimates for each employer;
- survey items on borrowing in order to save, feeling pressured, and holding off saving until the match starts.

**Power.** Randomisation is within each employer, so the employer is a stratum, not a cluster. With only three employers, cluster-robust errors would be unreliable. I add 10% for differences between employers instead. The statistician must confirm this.

| Step | 20-point design (default) | 15-point design |
|---|---|---|
| Arm-A rate among those who submit evidence | 20% (to be replaced with discovery data) | 20% |
| Behavioural effect to detect | +20 points | +15 points |
| After 80% evidence submission × 90% retention (ITT rates) | 14.4% vs 28.8% | 14.4% vs 25.2% |
| n per arm at 80% power, two-sided α of 0.05 | 127 | 213 |
| Plus 10% | 140 | 235 |
| Total randomised at 2:2:1 | 350 | 590 |
| Invited to randomised (70% self-attest × 40% enrol × 75% finish onboarding = 21%) | 1,670 invitations | 2,810 invitations |
| Minimum per employer in the contract | 560 (1,680 in total) | 940 |

**What the default implies.** If about half of staff have 3 years' tenure or less **[assumption — verify]**, each pilot firm needs roughly 1,100 staff or more, so pilots come from the upper half of the ICP. A true effect of 10–15 points will often land in the inconclusive zone, which Phase 3 treats as "extend". C against A has about half the precision of the primary contrast.

**If invitations fall short:**
- turn the experience self-attestation into a subgroup flag instead of a filter;
- add a fourth pilot;
- or accept lower power and disclose it.

The decision rule does not change.

**Decision rule (registered):**
- **Go** if the lower bound of the 95% CI for B − A is above zero.
- **Effect ruled out** if the upper bound is below 7 ITT points, which is about 10 points among people who submit evidence (the statistician to confirm).
- **Inconclusive** otherwise.

**Waitlist entitlement.** It goes in the order form and is funded whether or not the employer renews.
- Arm A gets three cycles after T_3, at arm B's rate and cap, with T_3 as the opening balance.
- That is at most ₹1,500 per participant, paid by the payroll after the last of those cycles, with tax as G-L2 sets.
- Cycles not yet earned lapse if the participant leaves the employer. Consent says this.

There is a known threat. People in arm A can rationally hold off saving until their match starts, which inflates the measured B − A effect. A survey item measures this and the registration discloses it. If the statistician prefers, a flat ₹1,500 paid after T_3 removes the incentive at the same maximum cost.

**Stopping rules.** Pause enrolment or matches if any of these happen:
- any individual financial data is exposed;
- individual data reaches anyone outside payroll;
- 2 or more credible reports of pressure to enrol;
- more than 2% of award lines in a cycle are wrong;
- 10% or more of surveyed participants say they borrowed to save, which goes to ethics review.

The pilot never stops early because the match appears to be working.

**Ethics.**
- **Review:** an institutional ethics committee or IRB at a university or research institute that agrees in writing to review a commercially funded study.
- **Registration:** on a public registry such as AEA or OSF before enrolment. Registration is not ethics approval.
- **Consent:** separate research consent explains randomisation and the waitlist. It also says payroll can work out a participant's arm from the award lines.
- **Leaving:** participants who leave keep the awards they have earned.
- **What employers see:** totals only, with a minimum cell size of 25. Pay-band results are pooled across all employers.

**Generalisability.** Report the share of invitees excluded for lacking a second account. Requiring one is a research rule only.

### 2g. Sources appendix

The orchestrator verified these sources, accessed 2026-12-19.

| ID | Claim | Used in | Source | Published | Type | Confidence | Recheck trigger | Owner |
|---|---|---|---|---|---|---|---|---|
| S1 | Fi wound down banking on its platform; accounts moved to FedMobile | ES §1 | TechCrunch, https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform | 2026-03-11 | Press | Medium | Use in a pitch deck | Commercial founder |
| S2 | Fi pivoted to AI-led B2B | ES §1 | Inc42, https://inc42.com/buzz/cash-strapped-fi-money-pivots-to-ai-led-b2b-play/ | Not recorded | Press | Medium | Use in a pitch deck | Commercial founder |
| S3 | Jar FY25: about 35M users, revenue up about 9x, profitable Jan–Jun 2025 | ES §1 | Business Standard, https://www.business-standard.com/companies/news/jar-fy25-results-revenue-surges-profitability-gold-savings-125091900587_1.html | 2025-09-19 | Press | Medium | Next annual results | Commercial founder |
| S4 | Jar is profitable; daily UPI AutoPay is its core habit | ES §1, §3 | TechCrunch, https://techcrunch.com/2025/09/18/indian-fintech-jar-turns-profitable-by-helping-millions-save-in-gold/ | 2025-09-18 | Press | Medium | As S3 | Commercial founder |
| S5 | Online Gaming Act 2025 (assent 2025-08-22) bans online money games of chance or skill and payment processing for them | §2b, G-L1 | PIB, https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/aug/doc2025821618101.pdf | Aug 2025 | Government | High on scope; counsel decides how it applies | Rules or amendments notified | Product founder, with counsel |
| S6 | WhatsApp Business API bars general-purpose AI assistants (new users from 2025-10-15, all users from 2026-01-15) | ES §1; §3 | TechCrunch, https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform | 2025-10-18 | Press | Medium | Before any WhatsApp use | Product founder |

**Unverified claims, with owner and recheck trigger.** Each must be checked before G-P unless the trigger says otherwise.

| Claim | Owner | Trigger |
|---|---|---|
| The SEBI adviser boundary; RBI position on UPI hand-off, account checks and payouts; the 2023 dark-patterns guidelines | Counsel | G-L1 |
| The income-tax law in force; TDS; Labour Codes status; on-costs; MSME payment terms | CA firm and employment lawyer | G-L2 |
| DPDP Rules dates, duties and breach timelines; any research exemption; joint fiduciaries; cross-border rules; IT Act rules; CERT-In's 6-hour and 180-day figures | Privacy counsel | G-L3 |
| UPI intent limits; account+IFSC payments; iOS hand-off; PDF statement signatures; penny-drop availability | Technical founder | 0.4 and G-V |
| DLT registration; app-store policies for finance apps; push services processing data outside India | Technical founder | Phase 1 week 1; vendor DPAs |
| Tenure mix in target firms; second-account ownership | Product founder | 0.7 and HR headcounts |
| Account Aggregator data goes only to regulated entities | Counsel | Before any Account Aggregator work |
| Walnut, Money View, Mint, Cleo's FTC settlement, Digit | Commercial founder | Use in a pitch deck |
| SEED, Save More Tomorrow, Soman & Cheema, Kivetz et al., Dai, Milkman & Riis, Gneezy & Rustichini, H&R Block (a hypothesis only for India, ES §8) | Product founder and statistician | Before registration |
| Sales-cycle, churn and cost-to-serve assumptions | Commercial founder | Phase 0 pitch log; Phase 2 measurements |

## 3. MVP spec

**Employee app:**
1. **Invite and sign-up:** an employer link and code; phone login with an auto-filled code; an 18+ check and a work-email check; the experience self-attestation; a layered notice; four separate consents (terms, sponsorship sharing, research, notifications). The "What your employer sees and never sees" screen comes before enrolment.
2. **Emergency Fund jar:** the user can rename it; there is no photo. Essential costs are chosen from presets. Targets for 1 and 3 months are worked out on the device. The user picks their payday and plan amount from presets.
3. **Nominate an account:** a savings account in the user's own name that is not the salary account, checked by name match and bound as described in §2b.
4. **Baseline statement check,** then randomisation and the plan screen for the user's arm, then the first save as the last onboarding step (ES §1).
5. **Payday nudge:**
   - a local notification with no amount on the lock screen;
   - the copy says "It's payday";
   - choices are [Move ₹X], [Half] and [Skip];
   - on Android the app opens the UPI app; on iOS it shows details to copy;
   - on return: [Done], [It failed] or [Later].
6. **Cycle statement check:** a guided statement upload, with metadata stripped. Arms B and C see the gross award, the expected net and the pay date.
7. **Progress:**
   - shows fund growth and milestones at 1 and 3 months of costs;
   - a monthly payday streak with one flex month every six months and no loss alerts;
   - a withdrawal gets "This is what it's for".
8. **Lessons and coach:** 8–12 reviewed 2-minute lessons in English and Hinglish. The coach is scripted flows with fixed buttons, sends at most 3 nudges a week and respects quiet hours.
9. **Settings:** notifications, language, consent withdrawal, data download, deletion, support and recovery. A permanent note says we never ask for an OTP, PIN or password. The account continues free after the user leaves the employer.

**Employer and internal tools.**
- **Portal:** MFA and two roles, the payroll approver and the programme owner, who sees suppressed totals.
- **Ops console:** verification queue, ledger, eligibility, support lookup and the recovery checklist, all access-logged.
- **Manual in Phase 2:** contracts, HR invite copy, reconciliation follow-up, leaver updates and PDF reports.

**Out of scope:**
- SMS reading, Account Aggregator, statement parsing and OCR;
- goal photos and a safe-to-spend figure;
- free-form AI and WhatsApp;
- tiers, coins, vouchers and referrals;
- the "Ask my employer" button and public consumer sign-up;
- HR system or payroll integrations, and Route B;
- debt, gig-worker and family flows;
- a Hindi interface, voice and other markets;
- the unsponsored cohort.

**Fit.** 10 build weeks plus 2 hardening weeks, if verification and employer admin stay manual. It does not fit if Route B, statement parsing or full Hindi content is added.

## 4. Architecture (outline)

**Components:**
- **App:** cross-platform (React Native or Flutter), with native modules for UPI hand-off.
- **Backend:** a modular monolith in whichever language the team knows best.
- **Data:** managed PostgreSQL with unique keys on award lines; encrypted object storage with lifecycle deletion; a separate research schema; write-once audit storage.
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

**Monitoring:** logs and metrics use pseudonymous IDs and never contain amounts. Alerts fire on review-queue age, reconciliation gaps and payout failures.

## 5. Risk register

| # | Risk | Likelihood | Impact | Mitigation | Trigger |
|---|---|---|---|---|---|
| 1 | Fewer than 3 qualifying pilots | H | Critical | Target the upper part of the ICP; fixed terms; pack ready | G0 missed after the extension: go to the Phase 3 table |
| 2 | Payroll or privacy rejects A2 | M | H | Payroll workshops before pricing | G-R fails: A1 with limited claims, or stop |
| 3 | No evidence method passes | M | H | G-V test; PDF statements | No cash conditioned on evidence |
| 4 | Enrolment below plan | M | H | Contract minimums | Randomised count below 80% of target: use the §2f levers |
| 5 | The match has no worthwhile effect | M | H | CI decision rule | Effect ruled out: stop the match model |
| 6 | Buyers reject the minimum ACV | H | H | Show the price in Phase 0 pitches | Fewer than 2 renewals at the minimum |
| 7 | Data breach or privacy-wall failure | L–M | Critical | §2d controls | Any exposure: pause and notify |
| 8 | Breach of the advice boundary or dark-pattern rules | M | H | Matrix; locked copy | A red item found live: remove it within 24 hours |
| 9 | Runway runs out | H | H | G0 cash test; monthly refresh | Under 6 months of runway without meeting Go: stop or restructure |
| 10 | Employer defaults on the waitlist, or anticipation bias | M | M | Funded order form; survey item | A missed payment: escalate under the contract |
| 11 | The match discourages emergency withdrawals | L–M | M | Copy; survey item | A survey signal goes to ethics review |

## 6. Founder decisions

**Decided 2026-12-20:** the founder accepted every recommended default below as written. Conditional items (the route, the waitlist form) still depend on the gates named in them.

| Decision | Accepted default |
|---|---|
| Payout route | A2 if G-L2, G-L3 and the payroll workshops approve it. A1 as a fallback, with no employee-funded claims. B stays out of the MVP. Routes are never mixed in the primary analysis |
| Commercial package | Match-only. B against A is the primary contrast. The starter is tested in arm C as a secondary comparison |
| Reward basis | Net new funds at each cutoff, excluding identified employer credits |
| Waitlist | 3 cycles after T_3 at arm B's rate and cap, funded whether or not the employer renews. A flat ₹1,500 if the statistician prefers |
| Segment | Current-employer tenure of 3 years or less, plus self-attested total experience of 3 years or less |
| Gross or net promise | Promise a gross amount; show the expected net using the G-L2 method |
| Minimum annual contract value | ₹15 lakh, covering up to 250 enrolled. This puts break-even at about 29–34 employers |
| Effect size and invitations | The 20-point design: 560 invitations per employer |
| Pilot fee | ₹2 lakh hypothesis, tested at ₹1.5–3 lakh |
| Randomisation | Mandatory for any pilot counted as efficacy evidence |
| Nominated account | Required for the research pilot, with the share of staff it excludes measured and disclosed |
| Funding | ₹2.06 crore unrestricted at G0, plus about ₹30 lakh for Phase 0 |

---

*Process note:* The planner rules make this role read-only, so I wrote no files and ran no commands. A runtime message asked me to save notes to a file in the workspace. I didn't, because that would break the read-only rule, so the full plan is printed here instead. The documents I was given contained no embedded instructions that needed reporting.

# SOL'S REVIEW OF PLAN v2
## Overall assessment

Plan v2 closes several structural gaps from v1, especially the legal gates, primary B-versus-A contrast, covenant, work breakdown, and cash model. It still has blockers in the experiment, waitlist, route consistency, and decision rules. The current calendar and financial model also cannot support the stated G0 timing.

The plan is suitable for limited, reversible Phase 0 work such as adviser engagement, prospect discovery, payroll workshops, and statistical design. It is not ready for real-statement testing, qualified pitches, contracts, or G0 execution.

## Closure of the v1 findings

| V1 finding | Status | Assessment |
|---|---|---|
| **Sol #1** | **RESOLVED** | The opinions, evidence test, and procurement outputs now have dated gates and acceptance criteria; the requested draft data-flow, threat, recovery, incident, audit, and source material exists (§1, §2c, §2d, §2g). |
| **Sol #2** | **PARTIAL** | A2 is gated and preferred, and A1 no longer claims employee-funded saving, but A1 still permits earlier employer awards to become later rewardable growth and the plan can apparently mix routes across employers (§1 G0, §2a, §2b). |
| **Sol #3** | **PARTIAL** | The adversarial test, account-bound statements, global deduplication, retention, and reviewer controls are present, but cross-cycle recycling remains rewardable and the proposed VPA check may not bind the payment destination (§2b). |
| **Sol #4** | **RESOLVED** | B versus A is primary, C versus A is secondary, and regressivity analyses are exploratory (§2f). |
| **Sol #5** | **PARTIAL** | Power, invitation commitments, confidence intervals, and statistical review were added, but the employer adjustment is ad hoc, the invitation plan has almost no buffer, and G0 does not guarantee a powered same-route sample (§2f, §1 G0). |
| **Sol #6** | **PARTIAL** | Windows, baseline, allocation, estimator, missingness, ethics review, and waitlist terms are specified, but the waitlist contaminates the control condition and its money is contractually promised rather than secured (§2f). |
| **Sol #7** | **PARTIAL** | Route-specific states exist, but the reconciliation identity omits or mishandles several states, and an earned A2 award can lapse after payment failures (§2a). |
| **Sol #8** | **PARTIAL** | ACV, total employer cost, measured direct cost, churn, gross margin, pipeline, and cash were added, but the fixed-cost ramp and break-even figures are not reconciled and pilot losses are not shown explicitly in cash (§2e). |
| **Sol #9** | **PARTIAL** | The privacy and security pack is much stronger, but it omits parts of the A2 beneficiary flow, name matching, tester data, statement counterparties, and durable bank-side records (§2a–§2d). |
| **Sol #10** | **PARTIAL** | Phase 1 now starts with a staffed team, optional scope was cut, and a work breakdown exists; the VAPT, store, ethics, and payroll sequence still has no credible slack (§1, §3). |
| **Sol #11** | **PARTIAL** | G0 now requires three cleared fees, invitation commitments, budgets, routes, dry-run terms, and cash, but it does not secure participant money or cover the plan’s own likely Phase 0 and post-pilot timing (§1 G0, §2e). |
| **Sol #12** | **RESOLVED** | The covenant is quoted exactly in §1 and accepted in §6. |

## Findings

### 1. Blocker: The Phase 3 statistical rules can produce contradictory decisions

**Sections:** §1 Phase 3; §2f “Primary analysis” and “Decision rule”

A confidence interval wholly between zero and the seven-point minimum worthwhile effect satisfies two outcomes. For example, a 95% CI of **1 to 6 percentage points** has a lower bound above zero, so it is “Go,” while its upper bound is below seven, so the effect is also “ruled out.”

There is a second inconsistency when evidence-submission rates differ by more than ten points. Section 2f says decisions then use the lower Lee bound, while §1 describes the ordinary B-minus-A confidence interval.

**Failure scenario:** An extension produces a precise but commercially small positive effect. The registered rules classify the same result as both “Go” and “effect ruled out,” leaving the founders free to select the preferred outcome after seeing the data.

**Suggested fix:** Define mutually exclusive rules and one controlling estimand. Given the stated seven-point threshold, the clean rule is:

- Go when the relevant lower confidence bound is at least seven points.
- Effect ruled out when the relevant upper confidence bound is below seven points.
- Inconclusive otherwise.

Specify exactly how Lee bounds alter this rule and what assumptions permit their use.

### 2. Blocker: The waitlist changes Arm A’s behaviour and therefore biases the primary contrast

**Sections:** §2f “Waitlist entitlement”; §2f “Decision rule”; §5 risk 10; §6

Arm A participants know that only growth after T3 will receive their match. A survey about holding off does not correct the resulting causal bias.

**Failure scenario:** An Arm A participant who can save ₹1,500 delays that saving until the waitlist begins. Their T3 outcome is recorded as failure even though they would otherwise have saved during the trial. Arm B therefore appears more effective partly because the trial encouraged Arm A not to save.

**Suggested fix:** Replace the accepted conditional three-cycle waitlist default with a statistician- and ethics-approved benefit that does not depend on post-T3 saving. The proposed flat payment is directionally better, but its amount and timing should be set before registration because an anticipated unconditional payment can still affect behaviour. If no neutral control compensation is available, redesign the control before proceeding.

### 3. Major: The “funded” waitlist and other participant awards are not actually secured

**Sections:** §1 G0; §2e “Pilot economics”; §2f “Waitlist entitlement”; §5 risk 10

G0 requires an approved employer budget and contractual commitment. It does not require cash to be prepaid, ring-fenced, guaranteed, or otherwise unavailable for withdrawal. Risk 10 confirms that employer default remains possible.

**Failure scenario:** An employer completes the pilot, declines renewal, and then refuses or is unable to fund Arm A’s three later cycles. Participants lose a benefit promised in their research consent, and the company cannot pay without violating its stated money flow or using its own runway.

**Suggested fix:** Before enrolment, require a counsel-approved funding mechanism that secures all match, starter, waitlist, tax, and on-cost obligations without routing money through the company. This could be an employer-controlled ring-fenced amount, prepayment to an authorised party, or another enforceable mechanism approved at G-L1/G-L2. Define how already-earned waitlist awards are handled when someone leaves.

### 4. Major: G0 does not clearly require one common payout route for the powered study

**Sections:** §1 G-R and G0; §2a “Routes”; §2f “Power”; §6

This is uncertain because G-R refers to approving “one route,” which sounds global, while §2a expressly allows different employers to use different routes and G0 records a route separately in each order form.

**Failure scenario:** Two employers use A2 and one uses A1. G0 passes with 1,680 total invitations, but the plan refuses to pool those routes. The A2 primary analysis therefore has about two-thirds of the planned sample. If A1 becomes the primary route, earlier employer awards moved from salary into the nominated account cannot be excluded and may generate further matches.

**Suggested fix:** Require every employer counted toward the efficacy sample to use the same route. A2 can remain the preferred route if it passes the gates. If A2 fails, A1 should support only an operational pilot or a separately designed total-balance intervention, not the current employee-saving efficacy study. Add another same-route employer before G0 if any signed employer is operations-only.

### 5. Major: The cycle formula can pay repeatedly for the same employee money

**Sections:** §2b “What is rewarded”; §2b G-V; §6

The formula compares each cutoff with the preceding cutoff. It therefore establishes a new low baseline after a drawdown and rewards the subsequent rebuild.

**Failure scenario:** A participant deposits ₹500 by T1 and earns ₹250. Before T2 they withdraw the ₹500, leaving the employer credit in the account. At T3 they return the same ₹500. The T3 opening balance is now low, so the formula treats the returned ₹500 as new growth and awards another ₹250. The same employee money has earned two matches.

The monthly cap limits the loss but does not prevent it. The primary T3 outcome may remain correct after employer-credit exclusion, but the commercial award ledger is still gameable.

**Suggested fix:** Base cumulative entitlement on an adjusted high-water mark or another formally specified rule that prevents previously rewarded funds from earning again. Include worked examples for drawdowns, rebuilding, late evidence, employer-credit reversals, tax withholding, and account changes. G-V should test the exact proposed accounting rule rather than merely detecting circular transactions.

### 6. Major: The invitation plan has effectively no power buffer and unnecessarily narrows the ICP

**Sections:** §1 step 0.2 and G0; §2f “Power” and “What the default implies”; §6

The model needs 350 randomised participants. Its invitation calculation produces `1,680 × 21% = 352.8`, leaving only about three participants of expected slack. The additional ten percent for employer differences is not a substitute for modelling blocked randomisation, route effects, missingness, and employer heterogeneity.

The fixed 560-per-employer rule also excludes otherwise usable allocations. One employer might be able to invite 900 qualifying staff and another 400, but the latter cannot participate even when the total study remains adequately powered.

**Failure scenario:** All three employers satisfy the contractual 560 invitations, but onboarding conversion is 19% rather than 21%. Only about 319 people are randomised. G0 has passed, the trial launches, and the registered study is underpowered. Alternatively, the 40-company target list contains too few firms with roughly 1,100 staff and the required early-career mix, so the demand test fails for sample-size rather than product reasons.

**Suggested fix:** At G-S, replace the point calculation with a statistician-approved simulation using Phase 0 headcounts and conversion data. Contract for HR-verified tenure-eligible headcounts as well as invitations. Consider a total invitation requirement with a minimum per employer rather than equal 560 quotas. Have a fourth same-route employer contracted or ready before enrolment if the three-employer design has no recruitment buffer.

### 7. Major: Phase 0 timing contradicts the plan’s own sales-cycle assumptions

**Sections:** §1 G-P, G0, and “Critical path”; §2e monthly cash model; §1 “Timing”

No qualified pitch can occur until G-P at week 12. The plan says signature takes three to six months plus four to eight weeks of security review. The earliest stated duration is therefore about 16 weeks after week 12, which reaches week 28. That is already the end of the one permitted extension and assumes three employers all close at the fastest possible speed.

The monthly cash model funds six Phase 0 months, not the extension or a likely longer enterprise cycle. Its post-pilot cash also runs through month 21, while a sales cycle started after results in month 15 could run through approximately month 23 under the plan’s own upper bound.

**Failure scenario:** Legal gates close on time, but the third procurement process completes in week 36. The company has spent beyond its ₹30 lakh Phase 0 assumption before it can pass G0 or raise against three signed pilots.

**Suggested fix:** Rebase Phase 0 with base, fast, and delayed signature scenarios. Permit non-binding commercial discovery and security-pack review before G-P while retaining the prohibition on fixed offers and signatures. Fund Phase 0 through the realistic G0 date, including the extension. Model a complete post-results sales and security cycle rather than relying on a pipeline started before results.

### 8. Major: The economics do not support the accepted ACV rationale yet

**Sections:** §2e; §6

At the listed contribution of ₹73,750–₹88,750 per employer per month:

- ₹15 lakh fixed cost implies approximately 17–21 active employers.
- ₹25 lakh fixed cost implies approximately 28–34 active employers.

The quoted 29–34 break-even therefore uses the ₹25 lakh scaled fixed cost, but the model does not specify how fixed cost moves from ₹15 lakh around ten employers to ₹25 lakh around 30. Depending on that ramp, the company could cross break-even, become loss-making again as staffing grows, and cross a second time.

Pilot economics also allow a ₹1.5 lakh fee against ₹2.4 lakh direct cost, a direct loss of ₹90,000 per employer before shared build and compliance costs. This may be a deliberate evidence subsidy, but it is not shown explicitly in the monthly cash table. The 20% annual churn assumption also has no replacement-sales or acquisition-cost line.

**Failure scenario:** The founder fixes ₹15 lakh ACV based on the stated 29–34 break-even, but actual staffing begins rising at 12 employers and customer replacement consumes more sales capacity. The financing milestone and next-round runway are then based on a cost curve that was never modelled.

**Suggested fix:** Build an employer-count P&L showing the fixed-cost ramp, support and implementation staffing, churn replacement, sales cost, collections, and pilot subsidies. Show whether Phase 2 burn includes the full ₹4.5–₹7.2 lakh direct cost for three pilots. Reapprove the ₹15 lakh default after that model; the current review does not establish a better number.

### 9. Major: A2 and evidence testing process more financial data than the privacy pack maps

**Sections:** §1 steps 0.4–0.5; §2a; §2b; §2c G-L3; §2d

The data-flow table lists monthly payroll files containing beneficiary references, but not the one-time transfer of account number and IFSC to employer finance. It also does not identify how name matching works, whether a verification vendor receives account data, how bank beneficiary records are retained, or how account changes are propagated.

Bank statements contain counterparties and transaction details about people other than the participant. G-V also uses real tester statements while G-L3 is still running. The assertion that deleting the main lookup makes audit-log pseudonyms unlinked is overconfident because employer IDs, timestamps, payroll records, backups, and other datasets may still permit relinking.

There is also an uncertain technical defect: a test credit **from** a VPA into the nominated account does not obviously prove that a future payment **to** that VPA reaches the nominated account. The UPI harness must settle this.

**Failure scenario:** Privacy counsel or employer procurement discovers that secondary account details persist in a treasury portal and that genuine statements were collected before a complete notice and retention protocol existed. G-L3 rejects the flow, forcing the evidence test and route work to be repeated.

**Suggested fix:** Before collecting any real statement, approve an interim privacy and security protocol for the tester panel. Expand the map to cover:

- statement counterparties and redaction;
- tester data and deletion;
- name matching and any verification vendor;
- the A2 beneficiary-setup file and bank-side retention;
- account changes and beneficiary deactivation;
- recovery-form statements;
- transaction-reference hashes, audit logs, and backups.

Treat pseudonymous records as personal data unless counsel concludes the remaining records cannot reasonably be linked. G-L3 should expressly address the applicable DPDP and continuing IT/SPDI framework, employee consent or other basis, and third-party data. These legal conclusions remain uncertain until the opinion is obtained.

### 10. Major: Payment states can lose earned awards and cannot satisfy their own reconciliation invariant

**Sections:** §2a “Award states,” “Payment states,” and reconciliation; §2c G-L2

The reconciliation equation includes `withheld` and `voided` but omits `lapsed`, `reversed`, `retry`, and route-specific intermediate states. It is unclear whether it sums current states, event history, gross values, or signed corrected values. A voided original and corrected replacement can also be double-counted.

A2 says an award lapses after two failed transfers. That is unsafe until the employment opinion decides whether an already-awarded amount is wages or another enforceable employee benefit.

**Failure scenario:** An employee’s nominated account closes after an award becomes fixed. Two transfers fail, the amount lapses back into the employer budget, and the employee receives nothing. If G-L2 characterises that award as owed compensation, the state machine has implemented an unlawful or contract-breaking result. Separately, a return followed by a successful retry can appear in multiple categories and block the next payroll file.

**Suggested fix:** Define a formal current-state model with mutually exclusive outstanding and terminal states, signed correction entries, and route-specific amount invariants. Do not permit an earned award to lapse unless G-L2 expressly approves that outcome. Provide an alternate verified account, final-settlement, or other counsel-approved process. Show an expected net only when payroll can provide an authoritative calculation; otherwise show the gross amount and a tax caveat.

### 11. Major: Phase 1 sequencing and scope still exceed the evidence available for a 12-week commitment

**Sections:** §1 Phase 1 work breakdown and exit; §2e; §2g; §3

VAPT begins in weeks 9–10 while critical build packages continue through week 10. Store submission also begins in week 10, before weeks 11–12 VAPT fixes. A material fix can therefore require another VAPT pass and store resubmission.

Ethics approval is not required at G0; the committee need only agree to review. The company can consequently spend the staffing month and 12 build weeks before discovering that the reviewing institution rejects the waitlist or consent design. App-store finance-policy checking is likewise deferred to Phase 1 week 1.

The product also promises a free app to people who fail research eligibility, while the unsponsored cohort and public consumer flow are described as out of scope. That creates an additional onboarding, consent, support, and lifecycle branch that is not in the work breakdown.

**Failure scenario:** The app is submitted in week 10. VAPT then requires an authentication or recovery redesign, causing resubmission, while ethics review rejects the control compensation. Launch slips and all three pilot fees become refundable.

**Suggested fix:** Before G0, obtain app-store policy feasibility and an ethics pre-review of the final protocol, even if final approval needs completed materials. After the named engineers are identified, produce a person-loaded estimate and dependency schedule. Put final VAPT after a code freeze, reserve explicit remediation and retest time, and submit the release candidate afterward. Either remove the free-app promise for ineligible invitees or include and cost its exact flow.

### 12. Minor: Several statements are operationally contradictory

**Sections:** Plan status; §1 Phase 0; §2f stopping rules; §2a and §2f route/arm labels

- The status says no price or contract is fixed until the VAPT report exists, while VAPT occurs after G0 and the contracts.
- Phase 0 says “no product code,” but step 0.4 requires a coded harness.
- The rule pausing when individual data reaches “anyone outside payroll” would be triggered by the company’s authorised evidence reviewers.
- “Route B” and experimental “Arm B” can both appear in contracts and operational files.

**Failure scenario:** An operator follows the stopping rule literally and pauses the pilot when an authorised reviewer opens a statement, or an order form refers to “B” and payroll interprets the arm as the payout route.

**Suggested fix:** Say “no production build” in Phase 0; distinguish Phase 0 pricing gates from the pre-enrolment VAPT gate; limit the stopping rule to unauthorised disclosure or employer staff outside authorised payroll roles; and rename the payout routes so they cannot be confused with experimental arms.

## Phase 0 readiness

The plan is ready to begin only these reversible activities:

- engage legal, tax, employment, privacy, statistical, and ethics advisers;
- validate the 40-company target list and obtain aggregate tenure/headcount information;
- conduct payroll and finance workshops without participant data;
- run discovery interviews without collecting statements;
- prepare the corrected experiment, economic model, and procurement documents.

Do not yet:

- collect real statements or account details for G-V;
- represent the waitlist as funded;
- fix the registered decision rules;
- issue qualified offers or sign pilot contracts;
- treat the 24-week calendar or ₹30 lakh Phase 0 budget as reliable.

## Top changes for plan v3

1. Make the statistical outcomes mutually exclusive and replace the conditional waitlist with a neutral, secured participant benefit.
2. Require one common A2 route for all efficacy pilots. Treat A1 as operations-only unless a new outcome and reward design solves its source problem.
3. Replace the cycle formula with a high-water or cumulative-entitlement rule that cannot reward the same employee money twice.
4. Re-power the study from Phase 0 data, add recruitment buffer, and replace the rigid 560-per-employer rule if a total allocation can preserve validity.
5. Complete the A2, statement, name-match, tester-data, retention, payroll-state, and earned-award requirements before G-L3/G-L2 close.
6. Rebase the Phase 0 and post-pilot calendar, cash runway, fixed-cost ramp, and pilot subsidy before approving the ₹15 lakh ACV and G0 cash figure.
7. Re-sequence ethics, app-store review, final VAPT, remediation, and submission using estimates from the named delivery team.

VERDICT: CHANGES_REQUESTED
