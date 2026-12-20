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
