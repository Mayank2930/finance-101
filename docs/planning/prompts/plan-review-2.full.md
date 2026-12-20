PLAN REVIEW, ROUND 2 (product/operations plan, not a code diff). Ignore path:line; cite plan sections (§n). Severity
blocker/major/minor/nit; each finding needs a concrete failure scenario and a suggested fix. Say "uncertain" where you are.

This is a standalone personal venture (no link to GiftBrandz or any employer of the founder; ignore any GiftBrandz
context in the shared instructions). Below are: PLAN v2, your review of v1, and the orchestrator's binding triage that
told the Planner how to answer your v1 findings. The founder has ALREADY ACCEPTED all 12 recommended defaults in v2 §6;
challenge one only if you see a concrete reason it fails, and say what you would change it to.

Review for:
1. Closure: for each v1 finding (Sol #1–#12), is it RESOLVED, PARTIAL or OPEN in v2? One line each, with the v2 §.
2. New problems v2 introduced (e.g. A2 route: employer finance holding employee bank details; net-new-funds formula
   edge cases and gaming; funded waitlist and anticipation bias; 560 invitations per employer pushing pilots to ~1,100+
   staff firms; loss-making pilots at a ₹2 lakh fee; 24-week Phase 0 and runway).
3. Internal consistency: phase timing, G0 definition, economics vs cash model, power vs enrolment, MVP scope vs team.
4. Legal/tax/privacy/employment claims that are wrong or overconfident for India; anything that would stall a pilot.
5. Whether the plan is now good enough to start Phase 0 (non-code work), and what must change first if not.

End with: the top changes for plan v3 (ordered, only ones that matter before or during Phase 0), then
`VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.

# PLAN v2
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

# YOUR REVIEW OF PLAN v1
Plan v1 preserves the selected direction: employer-first, the stated ICP, service-fee revenue, and a scripted coach. The Phase 1 duration is consistently 10 build weeks plus 2 hardening weeks, and the Phase 0–2 budgets total roughly ₹89–105 lakh, consistent with the “about ₹1 crore” estimate.

It is not ready for approval. The central defect is that Route A1 and screenshot review cannot reliably distinguish employee money from employer money. That invalidates both match eligibility and the primary outcome.

## Findings

### 1. Blocker: Several required outputs remain future work

**Sections:** §0.3, §0.9, §2b, §2c, §2f

The memos are questions for advisers rather than written opinions. The security pack is an inventory of documents rather than the data map, threat model, recovery design, incident plan and audit-log specification. The sources appendix defines a schema and a recheck list but contains no source entries.

**Failure scenario:** Three employers prepay based on the proposed ₹1.4 lakh match budget and A1 payroll route. The tax memo later finds employer on-costs or a different withholding treatment, privacy counsel assigns different fiduciary roles, and procurement asks for a completed subprocessor map. The offer must then change or the pilots are refunded.

**Suggested fix:** Keep planning status explicitly incomplete until the following exist:

- dated legal, tax, employment and privacy opinions with route-specific conclusions;
- a versioned pre-build procurement pack, followed by VAPT evidence before enrolment;
- a populated source register using current official law and regulator sources where available;
- written acceptance criteria that translate each opinion into contract, product and payroll requirements.

The effective dates and obligations cited for the Income-tax Act, Labour Codes, DPDP Rules, CERT-In, DLT, Udyam and payout providers are uncertain on this record. Primary sources and advisers must settle them before pricing and contract signature, not merely before launch.

### 2. Blocker: Route A1 cannot calculate “own saving” as proposed

**Sections:** §2a A1, §2e primary outcome and measurement bias, §3.5–§3.7

Subtracting “the match paid that period” from nominated-account credits does not identify the source of fungible money.

**Failure scenario:** A month-one match reaches the salary account after month-one evidence review. The employee moves it to the nominated account in month two. It can then be treated as a month-two employee contribution, or the system may subtract a different month-two award that the employee never moved. The ₹500 starter creates the same problem but is not included in the stated formula. This can produce both false matches and false negatives.

A1 also weakens the product promise. The employer contribution reaches the spending account, not the emergency-fund account, unless the employee performs another transfer.

**Suggested fix:** Make payout selection a Phase 0 gate. Define a route-specific, event-timed accounting specification covering contributions, starter payments, gross awards, net payroll payments and payout dates. For the research pilot, prefer a route where employer credits are separately identifiable in the nominated account, such as A2, only if payroll, privacy and tax review approve it. If A1 remains necessary, do not claim exact employee-funded contributions without source-linked evidence, and do not infer the source by subtracting a same-period scalar. Do not combine different payout routes in one primary analysis without stratifying and powering for them.

### 3. Major: Screenshot review does not provide reliable external verification

**Sections:** §2a steps 3–5 and duplicates, §2e outcomes, §3.3–§3.6, §6 risk 3

The evidence process has several holes:

- The nomination flow records an account number and IFSC, but a UPI intent needs a destination VPA. The plan does not bind that VPA to the verified nominated account.
- `user + UTR` permits the same transaction image or UTR to be submitted by different users.
- A cropped screenshot can be edited or reused and may omit the account identity needed to bind it to the claim.
- Re-reviewing the same screenshot is not an independent audit.
- An authentic transfer can still be circular. A user can move money in for the screenshot, move it out immediately, receive the match, and satisfy the primary “verified saver” definition without creating a buffer.
- Images are deleted before the plan’s contemplated later fraud review could occur.

**Failure scenario:** Two participants submit the same edited credit image under different user accounts. Both pass because each has a distinct `user + UTR` key. Alternatively, a participant cycles ₹500 into and out of the nominated account every month and earns three matches while ending with no buffer.

**Suggested fix:**

- Decide whether the reward is for a transfer event or for net new funds present at a cutoff. If it is only for transfers, stop describing the outcome as a buffer created.
- Run an adversarial Phase 0 test using deliberate edits, replayed images, changed accounts and circular transfers.
- Bind evidence to the nominated account, period, amount and destination using masked bank-generated context.
- Apply duplicate detection across all users and employers, not within one user.
- Blind evidence reviewers to treatment arm where practical and independently validate a sample against known ground truth.
- Retain evidence through the audit and dispute window, then delete it.
- Test the major bank, app and operating-system combinations rather than only founders’ phones.
- If no evidence method has an acceptable false-acceptance rate, do not make cash awards or “verified” research claims from screenshots.

### 4. Major: The primary comparison does not identify the intervention intended for scale

**Sections:** §2e design and primary outcome, §1 Phase 3, §6 risk 9

Pooling B and C estimates the effect of two different packages: match-only and match-plus-starter.

**Failure scenario:** Arm B performs exactly like A, while the starter makes C perform much better. The pooled comparison reaches the 10-point scale threshold, and the company then sells a match-only product that the experiment showed did not work.

The proposed C-versus-B analysis by pay band tests the starter’s incremental effect. It does not establish whether the match itself is regressive.

**Suggested fix:** Choose the intended commercial package before registration:

- If the standard product is match-only, make B versus A the primary comparison and power it accordingly.
- If the standard product includes the starter, define B+C as separate interventions and make C versus A primary.
- Assess regressive effects through take-up, qualifying contributions and treatment effects by pay band. Treat these as exploratory unless the sample is enlarged enough to support interactions.

### 5. Major: The enrolment model and decision threshold do not support the power claim

**Sections:** §0.2, §2d assumptions, §2e sample size, §1 Phase 3

The model assumes 240 eligible employees per employer. A company at the lower end of the 200–2,000-person ICP cannot have 240 eligible employees. G0 does not require any minimum eligible population or invitation commitment.

The sample calculation assumes 50% enrolment and 360 participants. The scale criterion permits 35% enrolment, which yields only 252 participants from 720 eligible staff. The plan also states that a 10-point effect needs about 290 participants per comparison arm, while Phase 3 scales on a 10-point observed effect from the smaller study.

**Failure scenario:** Three 200–400-person firms prepay, but each has only 40 eligible first-job employees. G0 passes while the resulting trial cannot estimate the registered effect. A noisy 10-point point estimate then triggers scaling despite wide uncertainty.

**Suggested fix:**

- Add minimum eligible and invited counts to the pilot contracts and G0.
- Define whether “first job” is employee self-attestation or whether the segment is actually based on current-employer tenure. HR generally cannot establish a person’s complete work history without collecting more data.
- Recalculate power for the chosen primary contrast, expected evidence non-submission, attrition, employer heterogeneity and the actual enrolment floor.
- Use a confidence interval or another prespecified uncertainty rule for Phase 3, not only a point estimate.
- Obtain statistical review of the power calculation. The exact required number is uncertain until the intervention contrast and analysis method are fixed.

### 6. Major: The pre-registration is not operationally complete

**Sections:** §1 items 1.8 and 2.7, §2d match budget, §2e, §3.6

The day-zero balance needed for the secondary balance outcome is not collected in the app flow. “Three monthly periods” are not defined relative to enrolment, payday and payroll cutoff. A person enrolling after cutoff may have fewer eligible cycles within 90 days.

The waitlist promise is also undefined and unbudgeted. The ₹1.4 lakh figure covers B and C only. It does not cover the A-arm benefit beginning on day 91.

**Failure scenario:** An employer declines renewal after day 90. Control participants were promised a match “from day 91,” but the contract contains no funded duration, amount or payroll obligation. They receive nothing, creating an ethics and trust failure.

**Suggested fix:**

- Define enrolment cutoff, observation windows, late evidence, baseline evidence and payroll lag.
- Specify the exact waitlist entitlement: prospective or retroactive, number of cycles, rate, cap, tax treatment and payment deadline.
- Put the full waitlist budget and payroll obligation in the signed order form regardless of renewal.
- Prespecify the estimator, missing-data bounds, multiple comparisons, deviations and allocation procedure.
- Secure a reviewing institution that has agreed to review this commercial study. A public OSF registration does not itself constitute ethics approval.

### 7. Major: Payroll reconciliation is not route-specific

**Sections:** §2a steps 7–9 and payout routes, §2b tax memo, §2d match budget

Under A1, the match is a payslip earning line inside one net salary payment. Payroll will not normally have a separate bank payment reference for that component. The equation `approved total = paid + failed` also omits pending, voided, withheld, corrected and returned states.

**Failure scenario:** Payroll includes a ₹500 gross line, applies tax or another statutory treatment, and sends one net salary transfer. The app records ₹500 “paid” even though it cannot identify the employee’s net receipt or a separate payment reference. The employee disputes the amount, and neither party’s ledger can reconcile it.

**Suggested fix:** Define separate state machines for A1, A2 and B. For A1, record gross award, payslip inclusion, payroll-run status and any employer on-cost rather than pretending there is a separate payout reference. The tax and employment opinion must settle:

- gross versus net match wording;
- TDS, PF, gratuity, bonus or other wage consequences;
- starter treatment;
- employer on-cost;
- leaver and correction handling;
- what amount is shown in the app and funded in the budget.

### 8. Major: The break-even arithmetic is correct, but the operating conclusion is incomplete

**Sections:** §2d, §1 Phase 3, §5

The stated divisions produce approximately 76, 48 and 29 employers under the listed assumptions. The core conclusion is also correct: the first-job segment alone is not a sustainable account size at ₹200 PEPM.

The real break-even is likely higher because:

- ₹35 per participant assumes verification automation that is not in the MVP or costed;
- fixed cost will increase as 29–76 employers require sales, implementation, customer support and compliance;
- churn, non-payment, low enrolment and renewal discounts are absent;
- a per-enrolled price produces little revenue from a low-enrolment employer while employer administration remains;
- expansion to all staff changes the product, content, match budget and evidence base.

**Failure scenario:** Two employers renew, the effect estimate reaches 10 points, and Phase 3 scales. Ten narrow-segment employers contribute only about ₹1.98 lakh monthly against ₹15 lakh fixed cost. The same employers reject an all-staff rollout and its much larger match budget, leaving the business far from break-even.

**Suggested fix:** Make the pilot test the commercial assumptions that determine viability:

- minimum annual contract value or base platform fee;
- willingness to expand beyond the initial segment;
- total employer cost including match, starter and payroll on-cost;
- evidence-review cost and a validated automation path;
- procurement and cash-collection time;
- renewal contract value, not only intent to renew.

The Phase 3 gate should require signed expansion or a viable minimum contract, a measured gross-margin threshold and a credible sales pipeline. Ten employers should be described as a financing milestone, not a path to break-even.

### 9. Major: Privacy and security roles remain unresolved

**Sections:** §2b DPDP plan, §2c, §3 employer side, §4

The DPA assumes that fiduciary and processor roles can simply be assigned. The app independently determines purposes for coaching, product operation and research, so its role may differ by purpose. This is uncertain and requires counsel.

Other unresolved issues include:

- “India hosting” does not describe what push, SMS, email, crash-reporting and helpdesk providers transmit or process elsewhere.
- A pseudonymised research dataset may remain personal data if it can be linked back.
- “Notify the employer in aggregate only” may prevent the employer from performing its own incident duties.
- Downloaded payroll CSVs can leave the controlled portal and are not covered by deletion or handling rules.
- Append-only logs can conflict with erasure if they contain direct identifiers.
- A goal photo is in the MVP but absent from the data inventory.
- In-app-only support does not explain recovery after a lost phone or inaccessible account.

**Failure scenario:** An incident involves notification metadata processed by a subprocessor not shown on the India-only data map. The employer receives only an aggregate notice and cannot identify affected workers or meet its contractual obligations. Procurement or incident response then stalls.

**Suggested fix:** Obtain a purpose-by-purpose role analysis and create a complete data-flow map, including metadata and international processing. Define secure payroll-file delivery, expiry and deletion; incident information-sharing; lost-device recovery; backup erasure; and pseudonymous audit identifiers. Remove the goal photo unless it has a clear purpose and is included in the data map.

### 10. Major: The calendar assumes a staffed team and unproven dependency lead times

**Sections:** §1, §3, §5, §7

G0 closes at week 16, Phase 1 starts at week 17, and §7 says Phase 1 hiring waits for funding. That leaves no recruitment or onboarding time unless the engineers are already identified.

The build includes two mobile platforms, UPI native behavior, identity, four consent flows, evidence handling, a financial ledger, randomisation, an employer portal, an ops console, data export and deletion, security controls, content, VAPT remediation and store review. The weekly-versus-monthly streak is still unresolved. DLT, ethics review, account verification and store distribution remain external dependencies.

**Failure scenario:** The engineering team starts several weeks after G0. VAPT then identifies an authentication redesign near the scheduled launch, while store review and ethics approval remain pending. The employer’s promised launch date is missed and the refundable pilot fee must be returned.

**Suggested fix:** Start Phase 1 when the named team is staffed, not on a fixed week number. Produce a work breakdown and critical path before G0. Remove the goal photo, optional OCR, unresolved weekly streak and unsponsored cohort from the critical path. Arrange conditional hires or contractors before G0 without committing the full build spend. Align Phase 3 with the plan’s own 3–6-month sales cycle plus security review; selling ten new employers in weeks 47–60 is not credible unless that pipeline starts during the pilot.

### 11. Major: G0 can pass without enough contractual and financial commitment

**Sections:** §1 G0, §2d funding, §7

“Prepaid” is not fully defined. The fee is received, but the match budget is only committed. The order forms do not require minimum invitations, waitlist funding, randomisation, a chosen payout route or statutory payroll costs.

Funding is also inconsistent. G0 requires Phases 1–2 to be funded, while §7 says ₹2.5–3 crore should be raised before hiring, including later runway.

**Failure scenario:** Three small employers pay refundable pilot fees but commit too few eligible employees. The company raises only enough to complete Phase 2, passes G0, and then runs out of cash during the post-pilot sales cycle.

**Suggested fix:** Define G0 as:

- three cleared, non-cancellable pilot fees, except for specified supplier launch failure;
- signed commitments for minimum eligible invitations and randomisation;
- approved budgets for match, starter, waitlist and payroll on-cost;
- completed payroll dry-run terms and a legally approved route;
- unrestricted cash covering build, pilot, contingency and at least one full post-pilot sales cycle.

The four-week extension may preserve the same three-pilot requirement, but no Phase 1 spending or hiring should start with only two contracts.

### 12. Minor: The confirmed revenue covenant should be quoted exactly

**Sections:** §0.1, §2d

“Nothing to sell” is less precise than the accepted founder decision.

**Failure scenario:** A later partner proposes a bank referral fee and argues that it does not sell user data. The board policy does not clearly prohibit it.

**Suggested fix:** Use the confirmed wording directly: revenue comes only from transparent employer or consumer service fees; the company never sells user data or attention and takes no lending, investment, insurance, adviser-referral or spending-linked commission.

## Founder decisions

| Decision | Recommendation |
|---|---|
| **Payout route** | Do not approve A1 in its current form. Complete a route-selection gate after payroll workshops, UPI testing and legal advice. For the research pilot, prefer a route with a separately identifiable employer credit into the nominated account if A2 can pass privacy, tax and payroll review. Keep B out of the MVP. Do not mix routes in the primary analysis. |
| **Pilot offer and demand gate** | Retain the exact requirement of three prepaid pilots from about 20 qualified pitches. Treat ₹1.5 lakh as a price hypothesis until tested. Define cleared payment, cancellation rights, minimum invitations, match and waitlist budgets, and payroll on-cost. The extension may add time but must not reduce the threshold to two. |
| **Verification standard** | Reject screenshot-only review as sufficient “verification” until an adversarial Phase 0 test measures false acceptance and replay. Require account-bound bank context, global deduplication and an independent audit method. If that cannot be achieved, do not condition cash or causal claims on the evidence. |
| **Randomisation** | Make individual randomisation with a funded waitlist mandatory for pilots counted as efficacy evidence, subject to employment and ethics approval. A non-randomised employer deployment can test operations and willingness to pay but should not support efficacy claims. |
| **Funding** | Replace the single ₹2.5–3 crore estimate with a monthly cash model. G0 funding should cover build, pilot operations, all participant obligations, contingency and one full post-pilot sales cycle. The current estimate is plausible as a range but is not sufficiently supported as a precise raise target. |
| **Nominated-account rule** | Require a distinct self-owned account for the research pilot if it is necessary for measurement. Measure how many invited employees this excludes and disclose the resulting limits on generalisability. Do not make it a permanent product requirement until discovery shows that the target segment commonly has one. |

The founders must also decide whether the scaled package is match-only or starter-plus-match, whether the employer promise is gross or net, the minimum annual contract needed for viable economics, and the exact waitlist entitlement.

## Top changes for plan v2, ordered

1. Replace the A1 subtraction rule with a workable, route-specific method for identifying employee funds, and validate the complete evidence process against forgery, replay and circular transfers.
2. Obtain the actual legal, tax, employment and privacy opinions. Populate the sources appendix with current primary sources before final pricing and contracts.
3. Redesign the experiment around one commercial intervention. Recalculate sample size, add contractual invitation minimums, and align the Phase 3 rule with statistical uncertainty.
4. Fully specify and fund baseline measurement, payroll periods, evidence windows and the waitlist obligation.
5. Rebuild the commercial model around minimum contract value, full-workforce expansion willingness, measured verification cost, employer on-cost and growing sales/support costs.
6. Tighten G0 so three prepaid contracts also commit enough participants, payroll capability, randomisation and all participant funding. Define the exact runway amount.
7. Complete the purpose-specific privacy roles, data-flow map, payroll-export controls, recovery design and pre-build procurement artifacts.
8. Rebase the schedule on a staffed team and external dependencies, and remove unresolved or optional features from the pilot critical path.

VERDICT: CHANGES_REQUESTED

# ORCHESTRATOR TRIAGE GIVEN TO THE PLANNER
You are the PLANNER, revising your plan v1 into **plan v2** after Sol's review (both below). Same rules as before: standalone
startup, no repo code; cite plan/summary sections; tag own-knowledge claims **[assumption — verify]**; no invented statute
sections, prices or partner names. Print the full plan v2 (not a diff). Target 4,000–5,500 words; cut repetition rather than
content.

## Orchestrator triage of Sol's findings (binding)

ACCEPT and fix in v2:
- #2 Route A1 "own saving" subtraction — remove it. Make **payout-route selection a Phase 0 gate** (after payroll workshops,
  UPI tests, legal/tax advice). Default proposal for the research pilot: **A2 (employer bulk transfer into the nominated
  account, separately identifiable by narration)** if payroll, privacy and tax approve; A1 only as a fallback with no exact
  employee-funded claims; B stays out of the MVP; never mix routes in the primary analysis. Write route-specific, event-timed
  accounting and separate payroll state machines for A1 / A2 / B (gross award, payslip inclusion, run status, on-cost,
  pending/voided/withheld/corrected/returned).
- #3 Verification — decide what is rewarded: propose rewarding **net new funds held at a period cutoff** (closing balance
  vs opening balance, excluding identified employer credits), not transfer events, so circular transfers don't pay. Bind the
  UPI destination VPA to the verified nominated account; global (cross-user, cross-employer) duplicate detection; evidence
  bound to account/period/amount with masked bank context; reviewers blind to arm where practical; retain evidence through the
  audit/dispute window then delete; an **adversarial Phase 0 evidence test** (edits, replays, changed accounts, circular
  transfers) across major bank/app/OS combos with a false-acceptance threshold; if no method meets it, no cash conditioned on
  evidence and no "verified" claims.
- #4 Primary contrast — propose **match-only (B vs A) as the primary comparison** since match-only is the default commercial
  package; starter (C) is a separate arm with C vs A secondary; regressivity via take-up/contributions/effects by pay band,
  exploratory.
- #5 Power & enrolment — add minimum eligible and invited counts per employer to contracts and G0; define "first job" (self-
  attested first job vs current-employer tenure 0–3 yrs — propose current-employer tenure ≤3 yrs + self-attestation of early
  career, as HR can verify tenure only); recalculate power for B vs A with non-submission, attrition and clustering by
  employer; Phase 3 uses a prespecified confidence-interval rule, not a point estimate; require statistical review.
- #6 Pre-registration — define enrolment cutoff, observation windows vs payday/payroll cut-off, late evidence, baseline
  (day-0 balance evidence added to onboarding); a fully specified, **contractually funded waitlist entitlement**
  regardless of renewal (propose: 3 prospective cycles at the arm-B rate and cap); estimator, missing-data bounds, multiple
  comparisons, allocation procedure; a named type of reviewing institution (OSF registration is not ethics approval).
- #8 Economics — add a **minimum annual contract value / base platform fee**, employer total cost (match + starter + on-cost),
  measured verification cost with an automation path, churn/non-payment, growing fixed cost; Phase 3 gate requires signed
  expansion or a viable minimum contract, a gross-margin threshold and a pipeline; call 10 employers a financing milestone.
- #9 Privacy — purpose-by-purpose role analysis to commission (fiduciary vs processor per purpose); complete data-flow map
  incl. metadata and non-India processing by push/SMS/email/crash/helpdesk vendors; research data treated as personal data;
  employer incident information-sharing per contract; payroll-file secure delivery/expiry/deletion; pseudonymous audit IDs;
  lost-device recovery; backup erasure. **Remove the goal photo** from the MVP.
- #10 Schedule — Phase 1 starts when the named team is staffed, not at a fixed week; add a work breakdown and critical path;
  pre-arrange conditional hires/contractors before G0; drop goal photo, OCR, the unsponsored cohort and the unresolved streak
  from the critical path (pick a **monthly payday streak** for this monthly-paid segment); start the post-pilot sales pipeline
  during Phase 2; realistic Phase 3 timing given a 3–6-month cycle + security review.
- #11 G0 — redefine exactly as Sol proposes (cleared, non-cancellable fees except supplier launch failure; minimum invitations
  and randomisation committed; budgets for match, starter, waitlist and on-cost approved; payroll dry-run terms and an approved
  route; unrestricted cash for build + pilot + contingency + one full post-pilot sales cycle). Extension keeps the 3-pilot bar;
  no Phase 1 spend on 2 contracts. Replace the single raise figure with a **monthly cash model** table.
- #12 Quote the covenant exactly: "Revenue comes only from transparent employer or consumer service fees. We never sell user
  data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission."

PARTLY ACCEPT #1 (required outputs still "future work"): actual signed legal/tax/privacy opinions and VAPT evidence cannot
exist at planning time — they are Phase 0 deliverables. Do NOT pretend they exist. Instead: (a) make each one a dated Phase 0
gate that must close **before pricing and contract signature**, with written acceptance criteria that translate each opinion
into contract, product and payroll requirements; (b) deliver the pre-build procurement pack as an actual draft (data-flow map,
threat model table, recovery design, incident plan outline, audit-log spec) rather than an inventory; (c) populate the sources
appendix with real entries for the six sources below (verified by the orchestrator on 2026-12-19) and mark every other claim
"unverified — owner/recheck trigger".

Orchestrator-verified sources (accessed 2026-12-19):
1. Fi winds down banking on its platform, accounts to FedMobile — TechCrunch, 2026-03-11 — https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform
2. Fi pivots to AI-led B2B — Inc42 — https://inc42.com/buzz/cash-strapped-fi-money-pivots-to-ai-led-b2b-play/
3. Jar FY25: ~35M users, revenue 9x, profitable Jan–Jun 2025 — Business Standard, 2025-09-19 — https://www.business-standard.com/companies/news/jar-fy25-results-revenue-surges-profitability-gold-savings-125091900587_1.html
4. Jar profitable; daily UPI AutoPay core — TechCrunch, 2025-09-18 — https://techcrunch.com/2025/09/18/indian-fintech-jar-turns-profitable-by-helping-millions-save-in-gold/
5. Promotion and Regulation of Online Gaming Act 2025 (assent 2025-08-22; bans online money games of chance or skill and their payment processing) — PIB — https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/aug/doc2025821618101.pdf
6. WhatsApp Business API bars general-purpose AI assistants (new users 2025-10-15, all users 2026-01-15) — TechCrunch, 2025-10-18 — https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform

FOUNDER DECISIONS: present v2's open decisions as a table with your recommended default for each (use the defaults above:
A2 primary route, match-only commercial package, net-new-funds reward basis, funded 3-cycle waitlist, current-employer tenure
≤3 yrs). Also list: gross vs net match promise (recommend: promise a gross amount, show expected net after tax per the tax
memo), and the minimum annual contract value (give a modelled number).

