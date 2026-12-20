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
