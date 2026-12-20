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
