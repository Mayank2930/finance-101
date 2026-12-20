# Orchestrator triage of Sol's docs review (binding)

Sol's review is in `docs/product/reviews/sol-review-1.md`, findings #1–#19. Apply the resolutions below to the files you own. Wherever a resolution says **Proposed**, label it "Proposed (not yet decided)" in the docs and name the gate or person who decides. Plan v3 (`docs/planning/plan-v3.md`) was amended on 2026-12-21 for #1, #4 and #5; re-read the amended sections before editing.

1. **Phase 3 outcomes (#1).** Use plan v3 §1 "Phase 3: decide" exactly as amended. It is applied top to bottom and the first matching row decides: Safety hold (checked first), Go, Inconclusive, Margin hold (Proposed default; founder to confirm), Stop. Update tables and diagrams to match.

2. **Employer access (#2).** Use one access statement everywhere:
   - **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
   - **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files. They also get one-time account number and IFSC at beneficiary set-up.
   - **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.
   Remove "employer never sees individuals" claims and replace them with this statement. If any doc needs HR to see an enrolment list, mark it as an open decision for G-L3 and the contract.

3. **Arm A participation payment (#3).** Paying arm A only is the *default pending G-S and final registration*. Paying all arms is the alternative. Make eligibility configurable per arm in the design. Show both employer budgets at 250 enrolled: ₹3.5 lakh (arm A only) or ₹5.0 lakh (all arms), plus on-cost in each case. The commercial package is match-only. The pilot has three award types: match, starter (arm C) and participation payment. Remove "the match is the only cash reward". Every summary states the research-withdrawal condition (see #11) and that leavers are paid in final settlement.

4. **Phase 1 sequence (#4).** Use the amended plan v3:
   - the build is 14 weeks (10 build, 2 VAPT, 2 remediation and retest);
   - store submission happens only after the retest passes (weeks 15–16);
   - final ethics approval and the payroll dry runs run alongside VAPT and retest, weeks 12–15 (plan text corrected 2026-12-21).
   The pre-enrolment gate lists the full Phase 1 exit: acceptance tests, no open high or critical VAPT finding after retest, counsel-approved copy, payroll dry runs, ethics approval with public pre-registration, store approval, and rehearsed runbooks.

5. **Payday (#5).** The employer payroll calendar alone defines P_k, T_k, files and research windows. The user cannot change their payday. The user may set a *reminder preference* (day and time), and that is all it is. Data model: `Programme.pay_calendar` (P_k, C_k) is separate from `Employee.reminder_pref`. Fix the screen copy, entities, API and jobs to match.

6. **Account change (#6). Proposed, pending G-L2 and G-L3.** A state-by-state policy:
   - **Lines not yet in a file** (`computed`, `held`, `awarded`) are held until the new account is verified, then paid to the new account.
   - **Lines `in_file` or `approved` but not yet initiated:** payroll is asked to pull them. Pulled lines are superseded and re-issued to the new account. If payroll can't pull them, they are paid to the old verified account, unless the change is flagged as possible takeover (raised through recovery, or reported by the user), in which case payroll must pull them.
   - **`transfer_initiated` or `pending`:** these complete to the old account. They can't be recalled.
   - **Returned transfers:** these go to `failed_retry_due` and are retried to the new account once it is verified.
   The recovery rule "payouts continue to the verified account" applies to device or number recovery only, not to account changes.

7. **Identity trust boundaries (#7). All Proposed, decided by G-L3 and the contract.**
   - **Name source:** the employer's minimal eligibility record supplies the legal name. The account holder name on the bank-generated statement must match it after normalisation (case, initials, spacing, salutations). A mismatch goes to manual review with a documented reason, and a self-entered name is never enough.
   - **Eligibility:** the employer issues a per-person signed eligibility token (single-use invite code) from its HR system. Alternatively it uploads a minimal file of employee ID, work-email hash, legal name and a tenure-eligible flag. Either way the record carries provenance, an expiry, a leaver update and a retention rule. No full staff list ever reaches us. Leavers are notified by employer ID.
   - **Beneficiary disclosure:** account details are shown only inside an MFA-authenticated payroll session, with step-up authentication. They are shown once, expire after 48 hours, never appear in URL parameters, are never cached (no-store) and every view is audit-logged. Never by email.

8. **Ledger model (#8).**
   - **Model:** an immutable `AwardLiability` (one per participant, cycle and award type) plus separate `PayoutAttempt` / `PayrollFileLine` records. The current state is a *derived projection* over append-only events, not a mutable field.
   - **Supporting records:** `AccountSegment`, `EmployerCredit` (amount, narration, reversal link) and `OwnAccountTransferIn`.
   - **Idempotency:** unique keys for file generation (employer + run + version), file line (liability + attempt), status-file hash, and bank reference. Only one active immutable file version per employer and run. Replaying a status file is a no-op.
   - **Per-file invariant:** counts payout attempts in that file. The per-participant invariant counts liabilities, so one liability is never counted twice across retry files.
   - **ADR-01:** rewrite it to acknowledge payment-instruction risk. A duplicate or wrong file can cause a wrong transfer, and the controls above exist to prevent that.

9. **Analytics and research data flows (#9). Proposed.**
   - **Product analytics:** first-party, events stored in India, pseudonymous IDs, no amounts, names or arm. Retained 13 months, deleted with the account, and no third-party analytics vendor in the MVP.
   - **Eligibility events:** carry only eligible or ineligible, with no reason detail.
   - **Award-derived events** (`award_type` and similar): live only in the ledger and research store, visible to ledger and research roles, never on reviewer dashboards.
   - **Waiting list:** data is email (or phone) plus consent timestamp, stored in India, deleted on request or 24 months after the last contact.
   - **Research:** the data steward is an independent named person at the reviewing institution, or the statistician (to be named at G-S). The research workspace is controlled: approved analysis code runs on row-level pseudonymous data, and only reviewed aggregate outputs leave. There is never a row-level download.
   Add rows for all of the above to the data-flow and retention tables.

10. **Employer reporting (#10).** A fixed report schema, defined before build:
    - fixed cohorts (enrolment wave) and monthly time buckets;
    - counts only, no rupee totals per employer below programme level, and the programme-level award total shown only to the payroll approver;
    - a minimum cell of 25 plus complementary suppression;
    - no ad-hoc filters and no overlapping cuts;
    - month-on-month differencing protection: a change smaller than 25 between periods is suppressed, or the series is reported with lag;
    - automated derivability tests in CI.
    Final controls are a G-L3 requirement, not optional.

11. **Research withdrawal (#11). Proposed default, to be decided by the ethics committee and G-L3; keep it marked uncertain.**
    - Withdrawal stops all future research collection and use.
    - Data already collected stays in the pseudonymised research set only if the consent said so and the ethics committee approves; otherwise it is deleted and the linking key destroyed.
    - The participation payment becomes due at T_3 to arm-A participants still randomised and not withdrawn on that date. A participant who withdraws before T_3 is not paid. A participant who leaves the employer before T_3 without withdrawing is paid in final settlement.
    - Leaving the employer is not withdrawal from the research.
    The consent copy, the state model, the support scripts and the retention jobs all use this same rule.

12. **Restore safety (#12).**
    - Payment-state records (liabilities, attempts, files, status uploads) have point-in-time recovery with an RPO of near zero (synchronous durable transaction log). Other data may use the 24-hour RPO.
    - After any restore, file generation stays blocked until a reconciliation against the employer's status records and bank references passes.
    - Backup or native-durability coverage is stated separately for the operational, research, audit and tester stores.

13. **Incident reportability (#13).** Every incident, whatever its severity, gets a reportability assessment after containment against the legal criteria (CERT-In, the DPDP Board, affected users) and the DPA criteria. The notification paths come from that assessment. Keep the deadlines tagged **[assumption — verify]**.

14. **Launch and ICP (#14).**
    - Use "three P-Bank efficacy employers plus a reserve fourth" throughout.
    - Qualification follows plan v3 step 0.2: monthly payroll, a fixed input cut-off, a named benefits owner, and at least 400 HR-verifiable staff with 3 years' tenure or less (about 800 staff).
    - The broader 200–2,000 band is the *exploration-era target segment*. Mark it Proposed for post-pilot sales only, separate from G0 qualification.

15. **No attribution (#15).** Remove any mention of agents, models or AI writers from the docs. The orchestrator is fixing the README.

16. **H definition (#16).**
    - H is "the highest adjusted balance observed at an accepted cutoff", which includes growth above the cap.
    - Analytics uses ΔAB for the change since the previous cycle. G_k is reserved for AB(T_k) − H_{k−1}.

17. **Untagged claims (#17).**
    - Replace "EPF and NPS are locked away" with "retirement savings like EPF and NPS aren't designed for on-demand emergency use", tagged **[assumption — verify]**.
    - Tag the Jar GST claim **[assumption — verify]** or remove it.

18. **North star and streak (#18).**
    - Mark the whole north-star definition and the streak rules Proposed.
    - Separate a self-reported *habit streak* (UI, updated on the "Done" tap) from a *verified contribution* metric (analytics, updated on accepted evidence).
    - Remove the "early non-emergency withdrawal" metric. If needed, use an optional periodic survey that is not triggered by a withdrawal.

19. **Small conflicts (#19).**
    - Quiet hours: leave the times unset ("quiet hours: times to be decided").
    - Onboarding: "resumable; baseline review may take up to 1 business day" (Proposed).
    - Reconciliation diagram node: "all states reconciled, next file unblocked".
    - Anti-phishing copy, everywhere: "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password."

**General rules.**
- Keep plan v3 numbers exact.
- Keep the **[assumption — verify]** tags.
- Mermaid diagrams must keep parsing: quote labels, keep node IDs alphanumeric, no HTML.
- Don't touch files you don't own. Don't run git. Don't mention agents or models.
- Each file ends with a short "Open decisions" list, replacing any "Conflicts and gaps" section. Remove the gaps that this triage resolved.
