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
