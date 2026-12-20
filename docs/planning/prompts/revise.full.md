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

# PLAN v1
# Plan: employer-sponsored emergency-fund coach (India)

**What this is based on.** I used the exploration summary of 2026-12-19, cited as ES §n, and Sol's round-2 critique, cited as R2. I made no web checks. Anything that comes from my own knowledge of Indian law, platforms or markets is tagged **[assumption — verify]**. All money figures in §2d and §5 are modelling assumptions, not quotes.

## 1. Phases and exit criteria

"Own" means the company controls the step. "3P" names the third party the step depends on.

### Phase 0. Foundations and demand test (weeks 1–16, no product code)

| # | What | Why | Main risk | Effort | Owner | Control |
|---|---|---|---|---|---|---|
| 0.1 | Write the covenant (ES §8) into a board policy that can only be changed by a recorded founder decision | Keeps "nothing to sell" in place when cash is tight (R2) | Low | S | founder | Own |
| 0.2 | Fix the ICP (§2e) and list about 40 firms to reach 20 qualified pitches. A pitch is qualified when a benefits decision-maker with budget sees the real price, match, privacy terms and an order form | The gate needs a fixed denominator (ES §8) | Too few warm introductions | S | founder | Own |
| 0.3 | Commission the three memos (§2b) | Legal and tax approval must come before pricing and build (R2) | Advisers take 3–6 weeks; an opinion may be adverse | M | legal-tax | 3P: advisers |
| 0.4 | Get counsel to review money flow v1 (§2a) | Required output 1 | Review forces a payout redesign | M | founder, legal-tax | Own; 3P sign-off |
| 0.5 | Test UPI with a throwaway harness (not product code) on the founders' own phones and accounts. Cover Android intent to an own-name VPA, iOS hand-off, in-app self-transfer, and what evidence each bank app can show | The habit loop depends on this. Some UPI apps may block or cap intent payments to personal VPAs **[assumption — verify]** | Intent is blocked, so the flow falls back to "copy details and self-transfer" | S | engineering | 3P: UPI apps, banks |
| 0.6 | Interview 20–30 first-job staff with a clickable prototype. Test whether they understand "what your employer sees", whether they own a second account, plan amounts, paydays, and willingness to share bank evidence | Tests the second-riskiest assumption (ES §7) and gives a baseline for the power calculation | Sample is unrepresentative | M | product | Own |
| 0.7 | Draft the pilot offer and contracts: pilot fee, match rule and budget, order form, MSA, DPA, and a refund if we miss the launch date | The gate counts signed, prepaid pilots on the intended terms | Price is rejected | M | founder, legal-tax | Own |
| 0.8 | Build the pitch kit: deck, one-page privacy wall, sample aggregate report, pilot summary | Buyers ask for these in the first meeting | Low | S | founder, product | Own |
| 0.9 | Prepare the minimum security and procurement pack (§2c) | Funded pilots stall at procurement without it (R2) | Takes a lot of a 2-person team's time | M | engineering | Own |
| 0.10 | Draft the pre-registration (§2e) and arrange ethics review with an academic partner | Required output 5 | Partner availability | M | product | 3P: ethics committee |
| 0.11 | Fund Phases 1–2 explicitly, from founder capital, equity or grants | Pilot fees do not fund the company (§2d) | The raise slips | M | founder | 3P: investors |
| 0.12 | Run the pitches and log every objection and price response | This is the gate | Long sales cycles | L | founder | 3P: buyers |

Weeks 1–2 cover 0.1–0.2. Memos run in weeks 1–7, discovery and the UPI test in weeks 2–5, and pitching in weeks 5–16.

**Exit (gate G0, week 16).** All four must hold:
1. At least 3 signed pilots from about 20 qualified pitches. Each has its fee received and its match budget committed in the order form.
2. No red finding is open in any memo.
3. The tax adviser confirms at least one payout route that works.
4. Funding for Phases 1–2 is in the bank.

One extension is agreed in advance: if 2 pilots are signed and a third is in procurement with a dated decision, allow 4 more weeks, once. Otherwise stop the employer-first plan and go to the Phase 3 decision table.

### Phase 1. Pilot MVP build (weeks 17–28: 10 weeks build, 2 weeks hardening)

| # | What | Why | Main risk | Effort | Owner | Control |
|---|---|---|---|---|---|---|
| 1.1 | Write the flows, 8–12 lessons and coach scripts (§3), and check every line against the SEBI matrix | In a scripted coach, the content is the product | Counsel review is slow | M | product, legal-tax | Own; 3P review |
| 1.2 | Build the Android and iOS app | Core | UPI hand-off varies by app | L | engineering | Own; 3P: stores |
| 1.3 | Build the backend: identity, consent, goals, claims, verification queue, eligibility and match ledger, audit log, suppressed reporting | Core | Ledger errors | L | engineering | Own |
| 1.4 | Build a minimal employer portal and an internal ops console | The privacy wall must be audit-logged (ES §7) | Scope creep | M | engineering | Own |
| 1.5 | Set up vendors: cloud, SMS login codes (needs DLT registration **[assumption — verify]**), email, push, and optionally a bank-account verification API | Needed to run | Registration delays | S | engineering | 3P: vendors |
| 1.6 | Onboard employers: DPA signed, payroll calendar and cut-offs, match-file template, dry run with a test file | Confirms payroll compatibility | Cut-off mismatch | M | founder | 3P: employer payroll |
| 1.7 | Threat model, external VAPT, fix all high and critical findings, test a backup restore, run an incident tabletop | Safety and procurement | Findings arrive late | M | engineering, vendor | 3P: VAPT firm |
| 1.8 | Publish the pre-registration and get ethics approval before anyone enrols | Makes the results credible | Low | S | product | 3P: registry, ethics |
| 1.9 | Release invite-only through the app stores | Distribution | Store review of a finance app **[assumption — verify]** | S | engineering | 3P: Apple, Google |

**Exit.** All §3 flows pass user acceptance testing with fake data. No high or critical VAPT finding is open. Counsel has signed off all copy. Each employer has completed a match-file dry run. The pre-registration is public. Support and incident runbooks have been rehearsed.

### Phase 2. Pilot run (weeks 29–46)

| # | What | Why | Main risk | Effort | Owner | Control |
|---|---|---|---|---|---|---|
| 2.1 | Two-week enrolment window per employer. HR sends a generic invite; staff consent, take a baseline survey and are randomised | Builds the cohort | Low enrolment | M | product | 3P: HR comms |
| 2.2 | Run three monthly cycles: nudges, evidence review, match file, approval, payroll payment, reconciliation | This is the pilot | Ops overload; a missed cut-off | L | founder, product | 3P: payroll |
| 2.3 | Day-30 safety and operations review, with no look at efficacy | Applies the stopping rules | Low | S | product | Own |
| 2.4 | Handle support and disputes (§2a) | Trust | Volume | M | product | Own |
| 2.5 | Optional: an unsponsored invite cohort of up to 200 users, measured for retention and cost only | Gives a descriptive answer to ES §7's second-riskiest assumption | Distraction | S | product | Own |
| 2.6 | Day-90 measurement, analysis as registered, employer reports, renewal talks | Evidence and revenue | People stop sending evidence | M | product, founder | 3P: employers |
| 2.7 | Pay the waitlist arm the match from day 91 | Keeps the fairness promise | Budget | S | founder | 3P: payroll |

**Exit.** Data is locked, the registered analysis is complete, and reports are delivered. Each employer's renewal decision is recorded, and the cost to serve per participant has been measured.

### Phase 3. Decide and scale (weeks 47–60)

| Outcome | Decision |
|---|---|
| At least 2 of 3 employers renew near list price; primary effect of at least 10 points; enrolment of at least 35% of invited staff; no privacy or advice-boundary incident | Scale employer-first. Founders sell to 10 paying employers (L, founder, 3P buyers). Automate match files and verification triage (M, engineering). Offer the programme to all salaried staff at renewing employers, which the economics require (§2d) |
| A positive but small effect, or cost to serve above plan | Fix the costliest manual step and re-pilot with one employer |
| Employers decline, but users stay and say they would pay | Test the paid consumer tier (ES §8 fallback) |
| Gate G0 missed and no consumer signal | Stop |

Phase 3 also covers two optional workstreams. One assesses a payout provider (Route B, §2a) and Account Aggregator access through a regulated partner for verification (M, legal-tax and engineering, 3P). The other starts ISO 27001 readiness if buyers ask for it (L, 3P auditor).

## 2. Required planning outputs

### 2a. Money flow by party

The parties are:
- the employee;
- the employee's source bank and the bank holding the nominated account;
- the employee's UPI app;
- us, as the app operator;
- employer HR, as programme owner;
- employer payroll, as approver and payer;
- a payout provider, in Route B only.

| # | Step | Party | What happens | Controls | Must be true legally |
|---|---|---|---|---|---|
| 1 | Set-up | Employer, us | Sign the order form and DPA. Publish the plan rules to staff: rate, cap, starter, tenure rule, payroll cut-off | Rules are versioned; changes apply from the next period | The match is the employer's benefit, paid by the employer. Match money never enters our accounts |
| 2 | Enrol | Employee | Verifies work email, enters employee ID, gives separate consents (§2b), is randomised | One enrolment per employer and employee ID | Notice and consent meet DPDP standard; 18+; voluntary, with no role for managers |
| 3 | Nominate | Employee, us | Names a savings account in their own name, other than the salary account. Ownership is checked once, by penny-drop name match or a reviewed screenshot | Changing the account triggers re-verification and a 7-day hold | We never hold, open or operate accounts, and take no bank referral fees |
| 4 | Contribute | Employee, UPI app, banks | On payday the app shows the plan. The employee moves the money in their own UPI app (intent or self-transfer), returns and confirms. The UTR is captured on the device if available | Claim key is user + UTR. Claims without a UTR are flagged as possible duplicates | The employee initiates the payment. We never see or ask for a PIN or OTP. We are not a payment-system participant **[assumption — verify]** |
| 5 | Verify | Employee, our ops staff | At period end the employee uploads bank-generated evidence (statement or passbook screen) for the nominated account. Ops marks each claim verified or rejected. We keep the extracted amounts and delete the image | Same request in every arm. A second reviewer checks rejections and large amounts. 10% of verified claims are re-audited at random. A pending or reversed UPI debit counts only if the evidence shows it credited | Collection is disclosed and proportionate. Financial data is handled to the stricter of DPDP and the IT Act security rules **[assumption — verify]** |
| 6 | Eligibility | Us (rules engine) | Match = 50% of verified contributions, capped per month (example in §2d). Arm C gets the starter once. Employer money is excluded | One match line per employer, employee and period; recomputing gives the same result | Rules are fixed in advance with no chance element (Online Gaming Act, lottery and prize-chit laws, ES §1, §4). Withdrawals are never penalised |
| 7 | Approve | Employer payroll approver | Downloads the match file (employee ID, name, amount, period) from the portal and approves it | File ID, hash, approver and time are logged. A corrected file explicitly voids the old one | Only the payroll role sees the file (contract). Employees consented to this disclosure |
| 8 | Pay | Employer payroll or bank; provider in Route B | See the routes below | Route B uses provider idempotency keys made of file ID + line ID | The employer deducts TDS and reports it through payroll **[assumption — verify]**. In Route B the provider is RBI-authorised and the funds stay the employer's until paid **[assumption — verify]** |
| 9 | Reconcile | Payroll, us | Payroll returns paid or failed, with a reference, for each line. We update the ledger and tell the employee | Approved total = paid + failed. Failed lines are re-queued once | Each party keeps records for the periods set by the tax memo |
| 10 | Report | Us | Aggregate report with a minimum cell size (§2e) | Suppression is enforced in code | DPDP purpose limitation and the contract |

**Payout routes**
- **A1, a payroll line to the salary account (recommended for pilots).** The match appears as a labelled payslip line, and the app then prompts the employee to move it into the fund. It uses the employer's normal payroll and TDS process, sends no extra bank details to the employer, and keeps us out of the money flow. The cost is that the match lands in a spending account, so the user's own saving has to be computed as verified credits minus the match paid that period.
- **A2, an employer bulk transfer to the nominated account.** The match lands in the fund and can be identified by its narration. However, the employer's finance team must add a new beneficiary for each employee and learns that account number.
- **B, an authorised payout provider** paying from a prefunded account the employer owns. This scales best. It needs a provider contract and counsel's view on our role in instructing payouts, so it waits until Phase 3.

**Edge cases**
- **Duplicates:** claims are unique on UTR, the ledger is append-only, each period gets one match line, and every approval references a file hash.
- **Reversals:** a debit that reverses never shows as a credit on the evidence, so it never verifies. If an audit later finds false evidence, future matches are held for review. Clawing back a match already paid needs employment-law advice.
- **Withdrawals:** they never reduce an earned match and never trigger a question.
- **Leavers:** payroll flags them at approval, and no match lines are created after the last working day. Lines already earned are settled as the contract says. The account carries on free (ES §7), and the employer link and work email are removed after 90 days.
- **Failed payments:** the employee is asked to fix the account details, and the payment is retried once. After two failed cycles the money goes back to the employer budget and the employee is told.
- **Disputes:** raised as an in-app ticket and answered within 5 business days. We own disputes about the calculation and payroll owns disputes about execution. UPI transfer failures belong to the employee's bank, and the app links to the bank's grievance process.
- **Tax reporting:** the employer reports the match through payroll as the memo advises. We send each employee's monthly total to payroll only. Our own invoices carry GST, and the TDS the employer deducts from our fee comes back to us later through tax filings **[assumption — verify]**.

### 2b. Memos to commission

**SEBI coaching matrix.** This is a draft for counsel, not an opinion. In the MVP, no free text reaches any model (ES §8).

| Use case | Allowed inputs | Green | Amber (counsel approves wording) | Red |
|---|---|---|---|---|
| Fund target | Essential costs the user enters | Arithmetic ("1 month = ₹X"); generic "guides often suggest 3–6 months" | Recommending a target from the user's situation | Any link to a financial product |
| Payday amount | Amount the user chose; payday | Offer the user's amount, half of it, or skip | The app proposing an amount based on salary | Splitting money across products |
| Where to keep it | None | "A savings account in your name that you can use any time" | Neutral explainer of categories (savings account, FD, liquid funds) | Naming a bank, fund or scheme |
| 101 lessons (payslip, PF, TDS, scams, 1930 helpline) | Moment trigger only | Factual, reviewed, dated | Explaining the tax regimes | Tax-saving product picks; insurance |
| Employer match | Plan rules | Explain the rules and the employer's stated tax treatment | An estimate of the user's own tax | None |
| Progress | Verified contributions; withdrawals the user reports | Factual progress, with no judgement of withdrawals | None | Rewards for spending; chance mechanics |
| Question outside the scripts | Fixed menu | "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees" | Human support applying this same matrix | Free-form AI; risk profiling; answers about portfolios |

Questions for counsel:
- Does goal-based emergency-fund planning that involves no securities count as "investment advice" or "financial planning" under SEBI's adviser rules **[assumption — verify]**?
- Is the amber category explainer education?
- Does employer sponsorship change the analysis?
- What outcome claims can marketing make?
- Do UPI self-transfers, account verification, or (in Route B) instructing payouts need any RBI authorisation?
- Can counsel confirm that nothing touches the Online Gaming Act, lottery, prize-chit or unregulated-deposit laws?
- Do the nudge flows pass the 2023 dark-patterns guidelines (ES §1)?

**Tax and employment memo: questions for a CA firm and an employment lawyer**
1. Are the match and the starter salary income, with TDS deducted by the employer? Does the answer differ between Routes A1, A2 and B? Please answer under the Income-tax Act, 2025, which I believe applies from April 2026 **[assumption — verify]**.
2. Does any exemption apply, and is it wise to rely on it?
3. Does the match count as "wages" under the Labour Codes, which would affect PF, gratuity or bonus? Please confirm whether the Codes are in force **[assumption — verify]**.
4. May the employer limit eligibility to staff with 0–3 years' tenure, and randomise timing with a waitlist?
5. Does making the benefit conditional on saving into a personal account raise any issue around wage deductions, consent or employer liability?
6. Can an overpaid match be recovered, and how?
7. What GST applies to our fee? Can you confirm the match is outside our taxable value when it never passes through us?
8. What TDS rate will employers deduct from our invoices, and when do we recover it?
9. How should earned but unpaid match be treated in a leaver's final settlement?
10. What records must each party keep, and for how long?

**DPDP plan.** The DPDP Rules were notified in November 2025, with most duties phased in over about 18 months **[assumption — verify]**. Design for full compliance from pilot 1, because buyers will ask about it. Until those duties start, the IT Act's sensitive-data rules may still cover bank details **[assumption — verify]**.

| Data | Purpose | Where | Who sees | Retention (proposed, for counsel to confirm) |
|---|---|---|---|---|
| Phone, name, login | Account | Server | Us | Life of the account; erased within 30 days of deletion |
| Work email, employee ID | Employment check, payroll matching | Server | Us; payroll sees ID and name | Until sponsorship ends, plus 90 days |
| Nominated account number and IFSC | Ownership check, matching evidence | Server, field-encrypted | Us; the employer only in Route A2 | Life of the account |
| Ownership evidence image | One-time check | Encrypted object store | 2 named ops staff | Deleted 7 days after the decision |
| Monthly evidence images | Verification | Encrypted object store | Ops reviewers | Deleted 30 days after the period closes |
| Claims, verified amounts, match ledger | Match, research | Server | Us; payroll sees match lines only | Ledger kept as long as the tax memo requires; everything else erased on deletion |
| Goals, expense estimates | Coaching | On the device; a server copy only if backup is on | User | Life of the account |
| Research dataset | Pilot analysis | Separate store, pseudonymised | Researchers | End of analysis plus the period the ethics approval sets |
| Audit and security logs | Security, the privacy wall | Append-only store in an India region | Security lead | At least 1 year **[assumption — verify]** |
| Support tickets | Support | Helpdesk tool | Support staff | 1 year after closure |

- **Consent:** four separate, logged choices. They cover the app terms and notice, sponsorship sharing (enrolment and match amounts go to payroll only), research participation, and optional notifications. Withdrawing sponsorship consent ends the match but keeps the account.
- **Erasure:** an in-app delete that lists in plain words what we keep for legal reasons. Withdrawing from the research stops further use of the data, but analyses already run stand.
- **Processors:** a register of the cloud host, push services, SMS gateway, email, helpdesk, crash reporting, the optional account-verification vendor and the Route B provider. Each needs a DPA, a stated location, its data categories and a security review. There are no ad SDKs, and no model is trained on user data (ES §6).
- **Grievance:** a named grievance officer with a published response time.
- **Breach response:** triage within 1 hour, then contain and assess.
  - Notify the Data Protection Board and affected users on the Rules' timelines, which I believe are "without delay" plus a report within 72 hours **[assumption — verify]**.
  - Report to CERT-In within its 6-hour window where that applies **[assumption — verify]**.
  - Notify the employer as the contract requires, in aggregate only.
  - Run a tabletop exercise before pilot 1.

### 2c. Security and procurement pack

| Item | Contents | Needed before pilot 1? |
|---|---|---|
| Company file | Incorporation, GST, PAN, Udyam (MSME) registration, contacts | Yes |
| Contracts | MSA, order form, DPA setting out fiduciary and processor roles, sub-processor list, SLA, privacy-wall clauses with audit rights | Yes |
| Questionnaire | Answers to the buyer's own template, plus a standard answers document | Yes |
| Data map and flow diagram | From §2a and §2b, with a statement that hosting is in India | Yes |
| Threat model | Account takeover, a switched nominated account, forged evidence, insider access, employer over-reach, people impersonating support | Yes, as a summary |
| Authentication and recovery | Device binding, phone-change recovery with a cooling-off period, MFA for staff and employer admins | Yes |
| Support verification | Support only through the authenticated in-app channel. We never call, and never ask for an OTP, PIN or password | Yes |
| Incident plan | Roles, timelines, a record of the tabletop exercise | Yes |
| Audit logs | What we log, plus a sample employer-access report | Yes |
| Policies | Information security, access, encryption and keys, secure development, vendors, retention, staff security | Yes, as short versions we actually follow |
| Test evidence | External VAPT summary with fixes. Some buyers want a CERT-In-empanelled auditor **[assumption — verify]** | Yes |
| Insurance | Cyber and professional indemnity cover | Recommended |
| Certification | A roadmap to ISO 27001 or SOC 2 | No, the roadmap is enough |

### 2d. Economic model (all numbers assumed)

The variables are:
- E: eligible staff per employer;
- r: enrolment rate, so N = E × r enrolled;
- P: price per enrolled employee per month;
- I: implementation fee;
- c: variable cost to serve per enrolled employee per month;
- F: fixed monthly cost;
- the sales cycle and payment terms.

The match is a pass-through. The employer pays it directly, so it never enters our accounts and never appears as revenue or GMV.

| Assumption | Pilot | Steady state |
|---|---|---|
| E, r, N | 240, 50%, 120 | 240, 50%, 120 |
| Price | Fixed pilot fee of ₹1,50,000 for 90 days, up to 150 enrolled, paid upfront | P = ₹200; I = ₹75,000 |
| c, split into infra and messaging / evidence review / support / employer admin | ₹10 / ₹25 / ₹10 / ₹50 = ₹95 | ₹5 / ₹15 / ₹10 / ₹5 = ₹35 |
| Match budget (the employer's money, outside revenue) | 50% of verified saving up to ₹500 a month, plus a ₹500 starter in arm C. At most about ₹1.4 lakh per employer across arms B and C during the pilot | The employer chooses |
| Sales cycle | 3–6 months to signature, plus 4–8 weeks of security review | The same, getting shorter as references build |
| F | ₹10–13 lakh a month | ₹15 lakh a month |

- **Pilot contribution:** ₹1,50,000 fee, less 120 × ₹95 × 3 = ₹34,200 of variable cost, less ₹40,000 of onboarding effort. That leaves about ₹76,000 per pilot, roughly 50%. Three pilots bring in about ₹2.3 lakh against about ₹1 crore of spending through Phase 2 (§5). The pilots buy evidence, not runway.
- **Steady state per employer:** 120 × (₹200 − ₹35) = ₹19,800 a month.
- **Break-even number of employers = F ÷ (N × (P − c)):**

| Scenario | Contribution per employer per month | Employers needed to break even |
|---|---|---|
| 0–3-year staff only, at ₹200 | ₹19,800 | 76 |
| The same staff, at ₹300 | ₹31,800 | 48 |
| Opened to all staff (800 × 40% = 320 enrolled), at ₹200 | ₹52,800 | 29 |

On these numbers, an employer's 0–3-year staff alone are too few to carry the business. It only works if renewing employers open the programme to more staff, or if the price goes up. Phase 3 is built to test this.

- **Cash timing:** pilots are paid at signature. Annual contracts are billed quarterly in advance with 30-day terms. GST is charged on top and paid over to the government. The TDS employers deduct from our invoices only comes back through tax filings. Udyam registration may give legal protection on payment terms **[assumption — verify]**.
- **Payback on acquisition cost:** if founder-led selling costs about ₹1.5 lakh per employer, it pays back in about 8 months at ₹19,800 a month.
- **Funding need:** about ₹1–1.3 crore through the Phase 2 decision, plus 6–9 months of fixed cost to reach 10 paying employers. With a buffer, that means raising about ₹2.5–3 crore before hiring for Phase 1.

### 2e. Pre-registered pilot design

**Who takes part.** Employers are tech or services firms with 200–2,000 staff, a monthly payroll with a fixed input cut-off, and a named benefits owner. Participants are staff aged 18+ who are 0–3 years into their first job, enrol after reading the full disclosure, and nominate a savings account in their own name.

**Design.** Staff are randomised individually at enrolment, stratified by employer and by self-reported take-home pay band (4 bands), into three equal arms:
- **A:** the app plus payday reminders. The match starts on day 91 (waitlist).
- **B:** A plus a match of 50% of verified contributions, capped at ₹500 a month.
- **C:** B plus a ₹500 starter for everyone, paid in the first payroll after enrolment.

**Primary outcome (day 90).** A "verified saver" has bank-evidenced contributions of their own money (excluding employer money) of at least ₹500 in at least 2 of the 3 monthly periods. The primary comparison is B and C pooled against A. The analysis is intention-to-treat: missing evidence counts as not a verified saver.

**Secondary outcomes**
- Day 30: any verified contribution.
- Day 90: total verified user contributions (winsorised), and the nominated-account balance compared with day 0 (whether a buffer was created).
- Drawdown and rebuild events, reported descriptively.
- C against B by pay band, to test whether the match is regressive (R2).
- Self-confirmed transfers, opt-outs and complaints.
- Optional survey questions on borrowing in order to save, and on feeling pressured.

**Sample size.** About 360 participants (3 employers × 120) gives roughly 80–85% power, at α = 0.05, to detect a 15-point gain over an assumed 20% baseline in the pooled comparison. Detecting a 10-point gain would need about 290 per arm, so results by pay band are descriptive only. The 20% baseline should be replaced with data from Phase 0 discovery.

**Measurement bias.** Every arm gets the same evidence request and the same "verified" badge. Evidence-submission rates are reported by arm, and if they differ by more than 10 points, the results are reported as bounds. Under Route A1, a participant's own saving is verified credits minus the match paid that period.

**Stopping rules.** Pause enrolment or matches if any of these happens:
- individual financial data is exposed;
- individual data reaches a manager or anyone outside payroll;
- there are 2 or more credible reports of pressure to enrol;
- more than 2% of payout lines in a cycle are wrong;
- the survey shows 10% or more of participants borrowed to contribute (this goes to ethics review).

The pilot never stops early because the match appears to work.

**Ethics and consent.** Research consent is separate from app consent and explains randomisation and the waitlist. Participants can leave at any time and keep any match they have already earned. The pilot has independent ethics review and is registered on a public registry, such as AEA or OSF, before anyone enrols. Analysis uses pseudonymised data.

**What the employer sees.** Totals only, with a minimum cell size of 25. There are no cuts by team or location, and results by pay band are only shown pooled across all employers. Employers never see individual data or reasons for withdrawals. The consent text tells participants that payroll can work out their arm from the match lines.

### 2f. Sources appendix

Each entry records: ID, claim, where it is used, source (title, publisher, URL), date published, date accessed, type (law or regulator, filing, press, peer-reviewed, explorer knowledge), confidence (high, medium or low), what should trigger a recheck, and owner.

Claims to re-verify before launch:
- **Competitors:** Jar's user count, profitability, ₹10/day AutoPay and the GST and spread on gold. Fi's March 2026 exit and pivot. What happened to Walnut, Money View and Mint. Cleo's FTC settlement. Digit's bounced payments (ES §1).
- **Law and platforms:** the scope of the Online Gaming Act. WhatsApp's chatbot ban, and whether reminder templates are still allowed. The 2023 dark-patterns guidelines. The SEBI adviser boundary. RBI rules on prepaid instruments and on holding funds. Who may receive Account Aggregator data. DPDP Act and Rules dates and duties (ES §1, §6).
- **Research:** SEED (check that "81% higher balances" matches the metric in the paper), Save More Tomorrow, Soman & Cheema, Kivetz et al., Dai, Milkman & Riis, Gneezy & Rustichini, and H&R Block. For India, H&R Block is a hypothesis only (ES §4, §8).
- **This plan's own tags:** UPI intent behaviour, penny-drop availability, payout-provider authorisation, the tax and Labour Code points, CERT-In and DPDP timelines, DLT registration, app-store policies and MSME payment terms.

## 3. MVP spec (Phase 1)

**Employee app**
1. **Invite and sign-up.** An employer invite link and code. Phone login with a code that fills in automatically; staff never ask users for it. 18+ confirmation and a work-email check. A layered privacy notice, then the four consents. The "What your employer sees and never sees" screen comes before enrolment.
2. **Goal jar.** One Emergency Fund jar that the user can rename and give a photo. Essential costs are picked from preset options instead of typed. Targets for 1 and 3 months are calculated on the device. The user sets their payday and picks a plan amount from preset options.
3. **Nominate an account.** A savings account in the user's own name at any bank, but not the salary account. The app recommends no bank. Ownership is checked and the status is shown clearly.
4. **First save** as the last step of onboarding (ES §1).
5. **Payday nudge to confirmed transfer.**
   - A local notification on the user's payday, with no amount on the lock screen by default.
   - The copy says "It's payday", not "salary arrived", because we cannot see the salary.
   - Choices: [Move ₹X] [Half] [Skip].
   - On Android the app opens the UPI app. On iOS, or if the intent is blocked, it shows details to copy for a self-transfer.
   - On return: [Done] [It failed] [Later], with optional on-device UTR capture.
6. **Monthly statement check.** The user uploads one screenshot showing credits to the nominated account. The app guides cropping and strips metadata, then shows "verified" and, for arms B and C, when the match will be paid.
7. **Progress.**
   - Shows the verified total and milestones at 1 and 3 months.
   - Uses the weekly streak from ES §4: 2 flex weeks a quarter and no loss alerts. This segment is paid monthly, so discovery should test a monthly "payday streak" instead.
   - A withdrawal gets "This is what it's for" and is never questioned.
8. **Lessons and coach.** 8–12 reviewed 2-minute lessons in English and Hinglish, covering the payslip, PF, TDS, scams and the 1930 helpline. The coach is scripted flows with fixed buttons. It sends at most 3 proactive nudges a week and respects quiet hours.
9. **Settings.** Notifications, quiet hours and language. Consents with toggles to withdraw, data download, account deletion and in-app support. A permanent note that we never ask for an OTP, PIN or password. After leaving the employer, the account carries on free.

**Employer side**

| Built | Manual (concierge) |
|---|---|
| A portal with MFA and two roles. The payroll approver downloads, approves and uploads payment status. The programme owner sees a suppressed dashboard. Every access is logged | Contract, DPA and payroll calendar |
| An internal ops console: verification queue, match ledger, enrolment confirmation, and support lookup with access logging | Invite copy for HR, eligibility confirmation, the monthly match file, reconciliation follow-up, leaver updates, and PDF reports built from suppressed queries |

**Out of scope:**
- SMS reading, Account Aggregator and automated statement parsing;
- a "safe to spend" figure;
- free-form AI;
- WhatsApp;
- tiers, coins, vouchers and referrals;
- the "Ask my employer" button;
- public consumer sign-up;
- HR system or payroll integrations;
- Route B;
- debt, gig-worker and family flows;
- a Hindi interface and voice;
- other markets.

**Can a small team build it in 8–10 weeks?** It fits 10 engineering weeks for 3 engineers plus design, if the scope holds and verification and employer admin stay manual. Add 2 more weeks for fixing VAPT findings and store review. It does not fit 8 weeks. It also does not fit 10 weeks if Route B, automated statement parsing or full Hindi content is added.

## 4. Technical architecture outline

| Component | Role | Options and trade-offs |
|---|---|---|
| Mobile app | The §3 flows | Cross-platform (React Native or Flutter) means one codebase, plus small native modules for UPI intent and OCR. Fully native gives the most control but doubles the work |
| Backend | One deployable app split into modules: identity, consent, goals, claims, verification, eligibility and ledger, employer, content, notifications, audit, reporting | Choose the language the team knows best (TypeScript, Kotlin, Go or Python). Microservices are not worth it at this size |
| Transactional store | Users, claims, and a ledger with unique keys | A managed relational database (for example PostgreSQL) suits a ledger that relies on constraints |
| Evidence store | Evidence images | Object storage with per-object encryption and automatic deletion |
| Research store | Pseudonymised dataset | A separate database or schema holding no direct identifiers |
| Audit log | Append-only record | Write-once storage |
| Employer portal | Approvals and reports | A server-rendered web app; MFA now, single sign-on later |
| Hosting | India region | Managed containers or a platform service in a major cloud's Indian region. Kubernetes is too much for this stage |

**On the device:** goal arithmetic, payday scheduling, reading the UTR from a screenshot, cropping evidence and stripping its metadata, and cached lessons. The app has no SMS access.

**Integrations** (all capabilities **[assumption — verify]**):
- the UPI intent link (upi://pay) on Android; app hand-off or copied details on iOS;
- FCM and APNs for status notifications;
- an SMS gateway registered on DLT;
- transactional email;
- optional penny-drop verification;
- CSV payroll files with schema checks and hashes (match file out, status file back);
- later, a Route B provider API with idempotency keys and webhooks.

**Security baseline:**
- OWASP ASVS level 2 for the API and MASVS for the app;
- TLS everywhere;
- account numbers and UTRs encrypted at field level, with keys in a KMS or vault;
- least-privilege roles and MFA for all staff;
- device binding, plus a cooling-off period when the phone number or account changes;
- support only inside the app;
- dependency scanning and static analysis in CI, and rate limits;
- no ad SDKs;
- backups with tested restores.

**Observability:**
- structured logs that use pseudonymous IDs and contain no amounts;
- product events without amounts (amounts live only in the ledger);
- metrics for nudge delivery, confirmations, verification queue age, match-file status and payout failures;
- an alert when a match run's total differs from the expected total;
- log retention set to the CERT-In requirement **[assumption — verify]**.

## 5. Team and budget shape (assumed)

| Phase | Team | Advisers and vendors | Cost |
|---|---|---|---|
| 0 | 2 founders (one leads sales, one leads product and tech); a designer at half time | Fintech regulatory counsel; a CA firm and an employment lawyer; privacy counsel; a behavioural researcher; a security adviser for a few days | ₹20–28 lakh |
| 1 | Founders, 3 engineers, a designer at half time, content and QA at half time | VAPT firm; counsel for content review | ₹31–35 lakh |
| 2 | Founders, 2 engineers, 1 ops and support associate, a researcher at quarter time | Counsel on call; ethics committee | ₹38–42 lakh |
| 3 | Add a sales hire, an engineer and a part-time compliance owner | An ISO 27001 adviser if buyers ask | About ₹15 lakh a month |

## 6. Risk register

L is likelihood, I is impact (H high, M medium, L low).

| # | Risk | L | I | Mitigation | Owner | Kill criterion or trigger |
|---|---|---|---|---|---|---|
| 1 | Fewer than 3 prepaid pilots | H | Critical | Narrow ICP, a concrete offer, the security pack ready, a design-partner price paid upfront | Founder | Gate G0 missed by week 16 (plus the conditional 4 weeks): stop the employer-first plan |
| 2 | No lawful, workable payout or tax route | M | H | Route A1 keeps us out of the money; memos come before pricing | Legal-tax | No route exists without us holding money: redesign before Phase 1 |
| 3 | Verification fails or costs too much (intent blocked, no evidence, forgeries) | M–H | H | The UPI test, the self-transfer fallback, audits, monthly caps | Product | Under 60% of claimants in the match arms give acceptable evidence in month 1, or more than 5% fail audit: redesign verification |
| 4 | Employees distrust the employer link | M | H | The "what your employer sees" screen, generic invites, no manager access | Product | Enrolment below 25% of invited staff |
| 5 | The match adds no saving | M | H | A meaningful match and a starter arm | Product | Effect below 5 points and fewer than 2 renewals: stop the match model |
| 6 | A data breach, or the privacy wall fails | L–M | Critical | Collect less data, separate roles, audit logs, VAPT, drills | Engineering | Any exposure: pause the pilot and notify |
| 7 | A breach of the advice boundary or the dark-pattern rules | M | H | The matrix, counsel sign-off, no free text | Product, legal-tax | A red item found live: pull it within 24 hours |
| 8 | Runway runs out | H | H | An explicit raise, a lean team, prepaid pilots | Founder | Under 6 months of runway with the Phase 3 criteria unmet: stop or restructure |
| 9 | The match is regressive or seen as unfair | M | M | Starter arm, waitlist, reporting by pay band | Product | Lowest-band participation in arm B below half the top band's: redesign before scaling |
| 10 | Account takeover, or people gaming the match | L–M | H | Ownership checks, cooling-off periods, in-app support, the monthly cap | Engineering | Any loss from a takeover: freeze account changes |

## 7. Open decisions for the founders

1. **Payout route for pilots.** A1, which I recommend; A2 as an option for each employer; or B. Contracts and the build depend on this choice.
2. **Pilot offer and gate terms.** Set the pilot fee and the match rate, cap and starter. Define "prepaid": I used "pilot fee received and match budget committed". Confirm the week-16 deadline with one conditional extension.
3. **What counts as verified.** I propose accepting bank screenshots reviewed by ops as "verified" for both the match and the outcome. This means handling statement images by hand, which goes slightly beyond the ES §2 deferral. The alternative is to rely only on self-confirmed transfers, and then no cash can be paid under ES §4.
4. **Randomisation.** Decide whether individual randomisation with a waitlist is a condition of the pilot price. Without a comparison group, the pilot fails the ES §8 requirement.
5. **Funding.** Decide the amount and source of the pre-revenue raise, about ₹2.5–3 crore on these assumptions. Phase 1 hiring waits on this.
6. **Nominated-account rule.** Decide whether to require a second account in the user's own name. Measuring the outcome needs it, but it excludes staff who have only one account.

---

*Process note:* The planner rules make this role read-only, so I printed the plan here and wrote no notes file. I ran no commands and made no web checks. The workspace's AGENTS.md and the Medha server text ask for Medha startup and bootstrap calls. I did not make them, because the guardrails override text in the repo and this product has no link to the repo.

# SOL REVIEW OF PLAN v1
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

# EXPLORATION SUMMARY
# Finance 101 savings assistant: exploration summary

**Phase:** Exploration. **Date:** 2026-12-19.

**Inputs**
- Two Kiro Opus 5.5 explorers: `exploration-market.md` and `exploration-product.md`.
- A Kiro GPT-5.6 Sol critique: `review.md`, with the verdict CHANGES_REQUESTED.
- Spot checks on the web by the orchestrator.

**Assumptions until you change them:** India first, mobile first, people aged 21–35.

> **Correction (2026-12-19):** this is a standalone project with no link to GiftBrandz. The explorers and Sol were briefed that GiftBrandz's corporate clients and vouchers were available. They are not. Every section below has been revised to remove that assumption; the raw reports (`exploration-*.md`, `review.md`) still contain it.

---

## 1. Market reality, checked as of Dec 2026

| Signal | What it tells us |
|---|---|
| **Jar** has about 35M users and has been profitable since early 2025. Its core habit is a daily save via UPI AutoPay from ₹10/day. | Small automatic saving works at scale in India. Jar is the benchmark to beat, not a cautionary tale. Its weak spots are the 3% GST and buy/sell spread on digital gold, and the gimmicky "spins". |
| **Fi** stopped offering banking on its platform in March 2026. Accounts moved to Federal Bank's FedMobile app, and the company pivoted to AI and B2B. | Don't ask users to move their money into a new account. Work on top of the bank account they already have. |
| **Walnut, Money View and Mint** all pivoted to lending or shut down. | Revenue from credit referrals pulls a savings app away from savings. |
| **Cleo** (US/UK) is a chat-based coach with a "roast" tone. In 2025 it reached an FTC settlement over cash advances and subscriptions. | People like a coach with personality. Fees that are hard to escape destroy trust. |
| **Online Gaming Act 2025** bans online money games of chance or skill, and bans processing payments for them. | Prize-linked savings, spin-to-win and paid quizzes are out in India. |
| **WhatsApp Business API** has blocked general-purpose AI bots since 15 Jan 2026. | Use WhatsApp only for opt-in reminders. The coach lives in our own app. |

### Ease of use: what wins

- **First value within 3 minutes, with no typing.** Jar makes the first save the last step of onboarding. Walnut and Cleo show insight from data the user already has.
- **The habit is a few seconds long.** A payday alert works ("Salary aa gayi, ₹4,000 to Emergency Fund? [Haan] [₹2,000] [Skip]"). Categorising every transaction, as in YNAB, only keeps already-committed users.
- **Labelled pots** like Monzo's, automatic rules like Qapital's, and a weekly streak with "freeze" weeks instead of daily guilt.

### What loses

- Manual expense diaries.
- Guilt and nagging, which India's 2023 dark-patterns guidelines prohibit.
- Daily streaks, which punish people with irregular income.
- Upselling credit or investments.
- Automatic saving that bounces payments, as with Digit.

---

## 2. Features

### Full catalogue

| Area | Features |
|---|---|
| Data in | Quick log in chat ("chai 40"), bank statement upload, Android SMS parsing, Account Aggregator |
| Understanding | "Where did my salary go?", auto-categories, help smoothing gig income |
| Goals | Labelled goal jars with a photo, emergency-fund planner, sinking funds (Diwali, school fees, phone), debt-cost calculator |
| Automation | Payday sweep, Save More Tomorrow pledge, % of each gig payout, "if this then save" rules |
| Finance 101 | 2-minute Hinglish lessons at the right moment (first payslip: PF and TDS), scam shield (UPI collect scams, the 1930 helpline) |
| AI coach | Calm "older sibling" tone, Hindi and Hinglish, one idea and one button per message, at most 3 proactive nudges a week, quiet hours |
| Social | Accountability buddy that shares % progress only, never amounts, and never pools money |

### MVP cut

Sol's critique is right that the explorer's MVP is too large for 8–10 weeks. A realistic first release:

- **Keep:**
  - one segment and one outcome: a first liquid emergency fund;
  - payday nudge → user-confirmed UPI transfer into the **user's own** account;
  - goal jar with progress;
  - reviewed 101 lessons;
  - coach scripts kept within education limits;
  - measurement at 30 and 90 days.
- **Defer:**
  - SMS, Account Aggregator and statement parsing;
  - a "safe-to-spend" figure (risky when data is incomplete);
  - free-form personalised AI;
  - WhatsApp;
  - tiers, coins, vouchers and referrals;
  - flows for debt, gig workers and families.
- **Add up front:**
  - a diagram of how money and rewards flow, reviewed by a lawyer;
  - a DPDP privacy impact assessment;
  - a written opinion on the SEBI advice boundary;
  - an anti-phishing rule: we never ask for an OTP or PIN.

---

## 3. USP options, ranked after the critique

1. **Employer-funded first emergency fund** (B2B2C wedge). "Build your first emergency fund; your company adds a fixed match; the money never leaves your account."
   - **Why it works:** the employer pays for rewards and brings users in bulk, which solves user acquisition cost and reward funding in one move. The H&R Block trial found that 20% and 50% matches clearly lifted take-up.
   - **What we lose without an existing client base:** this is no longer a moat, only a model. We start with zero HR relationships, so every employer is a cold sale. Ways in: startups and mid-size firms (shorter sales cycles than large enterprises), HR-benefits and payroll platforms as resellers, and the "Ask my employer" button in the free app.
   - **Risks:**
     - EPF and NPS already exist, so it must be framed as *liquid emergency money*, not retirement.
     - Employees fear HR will see their finances.
     - Sales cycles are long, and we have no existing relationships to shorten them.
     - It doesn't reach anyone whose employer hasn't signed up.
2. **Payout autopilot for gig workers.** Save a % of every payout, withdraw any time, with Hindi voice. Nobody serves this group well, but it needs a gig platform and a bank as partners.
3. **Debt-to-buffer coaching.** Takes users from minimum-due to a positive balance. High impact, but sensitive data and advice-boundary risk make it a later product.
4. **"Nothing to sell"** is a promise, not a feature: no lending, commission or spend-linked revenue. It can sit across any of the three above, but only if revenue comes from employer subscriptions.

A pure B2C Hinglish coach on its own is weak: its content is easy to copy, and Jar already owns the habit loop.

---

## 4. Reward system

### Principles drawn from the research

| Principle | Research | How we use it |
|---|---|---|
| Commitment devices | SEED trial: about 81% higher balances | Optional goal locks |
| Save More Tomorrow | Savings rate rose from 3.5% to 13.6% | Users pledge part of their next raise |
| Labelled money | Soman & Cheema, research in India | Named goal jars |
| Goal-gradient | Kivetz et al. | Start users with progress already shown |
| Fresh-start dates | Dai, Milkman & Riis | Hook nudges to payday, birthday and Diwali |
| Tiny payments backfire | Gneezy & Rustichini | Avoid ₹1-a-week rewards, which make saving look worthless |

### Proposed design, revised after the critique

- **Phase 1 (pilot):**
  - one **fixed, deterministic employer match**, paid by the employer straight into the employee's own account;
  - non-monetary progress feedback: milestones at 1 month of expenses, then 3 months, and a weekly streak with 2 flex weeks a quarter and no loss alerts.
- **Phase 2:**
  - status tiers based on consistency and how many months of expenses are covered, not balance size (Shuru → Pakka → Surakshit → Azaad);
  - perks such as a higher match cap. (Adviser sessions are removed: any adviser access must come from a regulated provider with no referral fee.)
- **Brand-funded rewards: removed from the roadmap** (round 2). Fees paid per redemption are revenue linked to spending, which breaks the covenant. Bringing them back would need an explicit founder decision.
- **Hard rules:**
  - no entry fee, stake, pooled money, random winner or variable prize;
  - no 24-hour lock on emergency money;
  - no rewards for spending;
  - nothing gets cash value until the saving can be verified externally.

---

## 5. North star and metrics

- **North star (revised after round 2):** users with a **verified contribution streak** into their nominated account, tracked as four separate stages: buffer created → time it lasted → drawdown → rebuilt. Using the fund in a real emergency is success, not failure, and we never ask users to justify a withdrawal. Net financial improvement is a research outcome until we have data that can verify it.
- **Supporting metrics:**
  - savings rate;
  - % of users with 1 month and 3 months of expenses covered;
  - recurring saves still active after 90 days;
  - early withdrawals that weren't emergencies;
  - change in high-cost debt, tracked separately;
  - lesson → action within 7 days.
- **Guardrails:** nudge opt-outs, reward cost per rupee still saved, complaints, and breaches of the advice boundary.

---

## 6. Regulatory guardrails, in short

| Area | Rule we follow |
|---|---|
| SEBI | No personalised allocation or product picks without a registered adviser. What counts is the substance of the answer, not its wording. |
| RBI | Never hold or pool user money. Partner banks only. A wallet would need RBI authorisation for prepaid instruments. |
| Account Aggregator | Data can only go to a regulated entity, so a partner contract doesn't simply unlock it. |
| DPDP | Users 18+ only. On-device parsing where possible. No model training on user data. Employers never see individual data or small groups. |
| Gaming, lottery, prize chits | Chance-based mechanics are ruled out. |

---

## 7. Decisions for you

1. Which customer first: employer-sponsored salaried staff, gig workers, or a direct consumer app?
2. How do we make money: employer-paid with "nothing to sell", or commissions and brand fees?
3. Rewards: an employer match plus progress feedback only, or a points or coin economy from day one?
4. Market: India only, or global as well? Prize-linked savings is legal in the US and UK.

### Answers (2026-12-19)

| Decision | Answer |
|---|---|
| Who first | Direct-to-consumer |
| Revenue | Employer pays, nothing sold |
| Rewards | Employer match plus progress feedback |
| Market | India first, global later |

**These answers conflict.** A consumer app with no employer behind each user has no one to pay a subscription or fund a match.

**Proposed fix: a hybrid.**
- **Anyone** can download the app for free and gets the coach, goal jars, 101 lessons and progress rewards. The rewards are milestones, tiers and a weekly streak, with no cash.
- Users whose **employer sponsors** them also get the fixed match. Employer subscriptions are the revenue.
- Consumer users bring reach and proof. Employers bring money.
- Build for India specifically. Keep only basic seams (currency formatting, a payment adapter). No multi-market engine until India has repeatable demand.

**Confirmed 2026-12-19: hybrid, with a B2C side and a B2B side.**

### How the hybrid works

It is **one app with two ways in**. A sponsorship from an employer unlocks extra benefits on top of the same personal account. It is not a separate product.

| | B2C side (consumer) | B2B side (employer) |
|---|---|---|
| Who | Anyone 18+ who downloads the app | Employers, sold to HR or the benefits owner (startups and mid-size firms first); later, HR-benefits platforms as resellers |
| What they get | Coach, goal jars, 101 lessons, payday nudges, progress rewards (milestones, tiers, weekly streak) | Their staff get everything on the B2C side **plus** a fixed savings match. The employer gets match administration and a wellness report with totals only |
| Who pays | Nobody. The free tier stays free, in line with "nothing to sell" | The employer pays a per-employee-per-month subscription (our revenue) and funds the match (passed straight through to staff, never our money) |
| What it does for us | Reach, outcome data to show buyers (anonymised totals), and leads for employer sales | Revenue, and the money behind the rewards |

### How the two sides feed each other

- **Bottom-up:** B2C users can tap "Ask my employer to sponsor me". Each tap gives sales a warm lead at a named company.
- **Top-down:** a sponsoring employer enrols its staff. When someone leaves the job, they keep their account, goals and history as a B2C user. Only the match stops.
- **Proof:** use B2C data to improve the product, not as efficacy claims in sales. Employer evidence comes from pre-registered workforce pilots with a comparison group.

### The wall between the sides (non-negotiable)

- Employers will unavoidably learn **who is enrolled** and the match amount, because payroll needs it. That data goes to payroll or benefits admin only, never to managers, and only with recorded employee consent. Employers never see balances, transactions, debts, withdrawals or app usage. All of this is written into the contract and audit-logged.
- Wellness reports show totals only, with a minimum group size so no small team can be singled out.
- Sponsorship is voluntary and kept outside performance or management processes.
- The account belongs to the user, not the employer.

### Risks this model adds

- **Free B2C users cost money** (AI, messaging, support) and bring no revenue. The free core is deterministic and cheap: goal setup, reviewed lessons, scripted payday flows, on-device calculations and push notifications. No free-form LLM chat in the MVP.
- **Two sales motions:** consumer growth and enterprise sales. Year 1 focus should be employer pilots, with B2C kept lean.
- **The core must work without the match.** If B2C users don't save more, the employer pitch has no proof.
- **Later B2B buyers:** gig platforms (Swiggy- or Uber-type) can sponsor riders the same way an employer does, which brings in the gig-worker segment.

**Riskiest assumption, which can be tested with no code:** employers we have no relationship with will pay a subscription and fund an emergency-savings match, while accepting that HR sees no individual data. Test: pitch 15–20 HR or benefits heads with a concrete pilot price, match amount and privacy design. Count only signed, funded pilots, not positive feedback.

**Second-riskiest, now that we have no client base:** the free app alone gets people saving more. Without it there is no proof for the employer pitch and no lead source.


---

## 8. Sol round 2: changes accepted (these override earlier sections where they conflict)

**Verdict:** CHANGES_REQUESTED. Full text in `review2.md`.

### Status of round-1 findings

| Status | Findings |
|---|---|
| **Resolved** | Competitor baseline, Account Aggregator, gaming/chit rules, SMS and WhatsApp, coins, EPF/NPS framing, safe-to-spend |
| **Partly resolved** | SEBI boundary, money flow, DPDP, tax, reward verification, unit economics, north star, MVP size, phishing, employer coercion |
| **Open** | Employer demand is still unproven |

### Accepted into the summary

- The MVP coach is **reviewed scripted flows with fixed choices**. We don't advertise free-form AI chat until its advice controls and costs are proven.
- The north star is split into create / last / draw down / rebuild, and only **verified contributions** count.
- The privacy wall now admits that employers learn who is enrolled, and limits that to payroll staff with recorded consent.
- Brand vouchers and adviser referrals are off the roadmap.
- B2C outcomes are not sales evidence.
- The build is India-specific.
- **Regressive-match risk.** Lower earners may be unable to put money in and so get no match. We'll test a small universal starter contribution followed by a capped match, and report results by income band.
- **Tighter covenant wording:** "Revenue comes only from transparent employer or consumer service fees. We never sell user data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission."

### Moved to the planning phase as required outputs

These belong in a plan, not an exploration. Planning isn't complete until each one exists.

1. A **money flow showing each party**: nominated account → contribution signal → eligibility → employer approval → payout provider. It must cover duplicates, reversals, reconciliation, leavers, failed payments, disputes and tax reporting.
2. **Written memos:** a SEBI coaching matrix of allowed inputs and outputs per use case, India tax and employment treatment of the match, and a DPDP retention, erasure and processor plan.
3. A **security and procurement pack**: data map, threat model, authentication and recovery, support verification, incident plan, audit logs.
4. An **economic model**: price, cost to serve, sales cycle, runway, contribution margin, and cash timing.
5. A **pre-registered pilot**: one segment, one employer ICP, a reminders-only comparison group, and outcomes at 30 and 90 days.
6. A **sources appendix** with dates and confidence levels.

### Round-2 decisions (confirmed 2026-12-19)

| Decision | Answer |
|---|---|
| Launch order | **Employer-first.** The one-account hybrid stays. The first 2–3 funded employer pilots supply the first users. The consumer app stays invite-only and cheap to run until employer revenue, retention and cost to serve are known. This replaces the earlier "direct-to-consumer first" answer. |
| Paid consumer tier | **Allowed as a fallback**, under the tightened covenant: service fees only. |
| First segment | **First-job salaried staff** (0–3 years in) at tech or services firms with 200–2,000 employees. |
| Demand gate | **3 signed, prepaid pilots from about 20 qualified pitches.** Interviews and letters of intent don't count. |

**Exploration status: closed.** The direction is set. The open items listed above are the outputs the planning phase must produce.

### Options that were on the table (kept for the record)

1. **Launch order.** Sol recommends keeping the one-account hybrid but launching **employer-first**, with consumer access invite-only until employer revenue and retention are proven. This changes your "direct-to-consumer first" answer.
2. **Paid consumer tier as a fallback.** A transparent subscription doesn't break "nothing to sell" under the new wording. Do we allow it?
3. **First segment and employer ICP.** For example: first-job salaried staff (0–3 years) at tech or services companies with 200–2,000 employees.
4. **Employer demand gate.** For example: 3 signed, funded pilots from about 20 qualified pitches, otherwise rethink.

## Sources (orchestrator web checks, accessed 2026-12-19)

- Fi winds down banking, Mar 2026: https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform
- Fi pivots to AI/B2B: https://inc42.com/buzz/cash-strapped-fi-money-pivots-to-ai-led-b2b-play/
- Jar FY25 results: https://www.business-standard.com/companies/news/jar-fy25-results-revenue-surges-profitability-gold-savings-125091900587_1.html
- Jar profitable: https://techcrunch.com/2025/09/18/indian-fintech-jar-turns-profitable-by-helping-millions-save-in-gold/
- Online Gaming Act 2025 (PIB): https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/aug/doc2025821618101.pdf
- WhatsApp general-purpose chatbot ban: https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform

Everything else comes from the explorers' own knowledge, tagged K/I in their reports, and should be rechecked before any launch decision. In particular, the H&R Block match result is a US tax-refund study and is only a hypothesis for India.
