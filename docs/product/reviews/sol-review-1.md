## Findings

1. **Blocker — `08-delivery-roadmap.md`, “7. Phase 3: decide” and “Gate sequence”; `07-pilot-and-analytics.md`, “1.8 Decision rule”**

   The efficacy rule is mutually exclusive, but the overall Phase 3 outcomes are not exhaustive. For example, an efficacy result of Go, two qualifying renewals, and 55% gross margin satisfies none of the three rows. The same gap appears when efficacy is Go but a stop event remains unresolved. Conversely, the Inconclusive row could authorize an extension while a stop event remains unresolved.

   This leaves the founders without an approved action for plausible results. It is also a defect exposed from plan v3, so the docs cannot safely choose the missing outcome.

   **Exact fix:** amend plan v3 first to define the outcome for every combination of efficacy result, renewals, margin and unresolved stop events. Add a safety override covering both Go and extension cases. Then update the Phase 3 table and diagram. It is **uncertain** whether failed margin should mean Stop, an operational-only product, or a deferred decision; that requires a founder decision.

2. **Major — `01-product-overview.md`, “3. The offer and USP” and “7. What we will never do”; `03-user-journeys.md`, “What your employer sees and never sees” and “4. Programme owner”; `04-architecture.md`, “1. Architecture principles”; `05-security-privacy.md`, “2.3 Roles and permissions”; `07-pilot-and-analytics.md`, “2.4 Employer reporting”**

   The employer access boundary contradicts itself. Some sections say benefits staff can see who enrolled, while the portal role matrix says the Programme owner sees only suppressed totals. “Never show individuals to the employer” is also false because authorized payroll receives names, employee IDs, award amounts and beneficiary references, plus account details during beneficiary setup.

   If the Programme owner receives an individual enrolment list, that conflicts with the approved two-role design and may trigger the stopping rule for access outside authorized payroll roles.

   **Exact fix:** use one access statement everywhere:
   - Programme owner and managers: suppressed aggregate reports only.
   - Authorized payroll approver: individual name, employee ID, award type, gross amount and beneficiary reference, plus one-time account details for beneficiary setup.
   - No employer role: balances, transactions, withdrawals, debts or individual app usage.
   
   If benefits staff need individual enrolment data, mark that as a new unresolved decision requiring G-L3 and contract approval.

3. **Major — `README.md`, “Key terms”; `01-product-overview.md`, “5.1 Principles” and “5.3 Pilot arms”; `02-features.md`, “E4” and “E6”; `06-money-flow-and-ledger.md`, “4. The high-water-mark reward rule” and “11. Participant-funding mechanism”; `07-pilot-and-analytics.md`, “1.2 Arms”; `08-delivery-roadmap.md`, “10. Decision log”**

   The arm descriptions turn a conditional default into a final decision. Plan v3 makes Arm A-only participation payments the default, but the statistician and ethics reviewer may require the same payment in all arms. Most docs state Arm A-only as settled. `01-product-overview.md` also says the match is “the only cash reward in the MVP,” despite the Arm C starter and Arm A participation payment.

   If the build and contracts hard-code Arm A-only and G-S requires all-arm payment, the secured budget rises from ₹3.5 lakh to ₹5.0 lakh per employer before on-cost, and consent, allocation copy and payroll rules all change.

   **Exact fix:** label Arm A-only everywhere as “default pending G-S and final registration.” Make participation-payment eligibility configurable by arm and show both budget cases. Replace “the match is the only cash reward” with a distinction between the match-only commercial package and the pilot’s three award types. Every summary should also include the research-withdrawal condition and leaver treatment.

4. **Major — `08-delivery-roadmap.md`, “1. Phases at a glance,” “3. Timeline,” “5. Phase 1: build,” and “Gate sequence”**

   Phase 1 is called 14 weeks, but work packages run through week 15. The Gantt starts store submission before remediation and retest finish, contradicting the required sequence. Its pre-enrolment node lists only VAPT and ethics, while Phase 1 exit also requires acceptance tests, counsel-approved copy, payroll dry runs, store approval and rehearsed runbooks.

   This could lead to submission of an un-retested release or enrolment before all exit conditions close.

   **Exact fix:** make store submission depend on completed retest in the Gantt. Decide whether 14 weeks covers only build through retest or the entire Phase 1 exit; the latter has vendor-dependent store and ethics timing and cannot currently be promised as 14 weeks. List all Phase 1 exit criteria in the pre-enrolment node. It is **uncertain** whether week 15 is intended to be inside Phase 1 or a post-build waiting period; plan v3 must be clarified.

5. **Major — `02-features.md`, “E2. Emergency Fund jar” and “E5. Payday nudge”; `03-user-journeys.md`, “2. Employee: the monthly payday loop” and “Conflicts and gaps found”; `04-architecture.md`, “Logical data model,” “Proposed API surface,” and “Background jobs”; `06-money-flow-and-ledger.md`, “3. The cycle timeline”**

   The docs implement two incompatible payday concepts. The jar lets each user choose payday and schedules the nudge from it, while the money-flow contract fixes `P_k` per employer. `03-user-journeys.md` acknowledges the conflict but leaves the contradictory behavior in the operative specifications.

   A user-selected date different from payroll’s `P_k` changes `T_k`, evidence deadlines and whether the participant sees exactly three paydays.

   **Exact fix:** amend the source decision and define separate fields. Unless another decision is approved, use the employer calendar for `P_k`, `T_k`, files and research windows. Treat any user-selected value only as a proposed reminder preference, not as payday. Update the entity model, API, jobs and screen copy together.

6. **Major — `02-features.md`, “E3. Nominate an account”; `03-user-journeys.md`, “3b. Changing the nominated account”; `05-security-privacy.md`, “7.1 Account-change hold”; `06-money-flow-and-ledger.md`, “6. The award current-state model”**

   Account-change payment handling is contradictory. `02-features.md` says payouts continue to the already verified account, while the journey and security design put open lines in `held`. A proposed journey rule lets lines already approved continue to the old account, but that has not been decided.

   During an account takeover or legitimate account closure, these alternatives can either send money to an unsafe old account or hold money that payroll already initiated.

   **Exact fix:** define a state-by-state account-change policy. At minimum, distinguish:
   - liabilities not yet filed;
   - lines already in or approved for a file;
   - transfers already initiated or pending;
   - returned transfers.
   
   Mark the policy Proposed until G-L2 and G-L3 approve it. Do not reuse the recovery rule that payouts continue to the existing account as if it automatically governed account changes.

7. **Major — `02-features.md`, “E1. Invite and sign-up,” “E3. Nominate an account,” and “P2. Beneficiary set-up”; `03-user-journeys.md`, “1. Employee onboarding,” “4. Programme owner,” and “Conflicts and gaps found”; `04-architecture.md`, “Logical data model,” “Proposed API surface,” and “14. Gaps and open items”; `05-security-privacy.md`, “4.2 Data-flow diagram”**

   Three identity trust boundaries are missing:
   - No authoritative source for the “profile name” used in account-holder name matching is defined.
   - No per-person mechanism for HR-verified tenure is defined. The proposed no-staff-list flow does not explain how an invite is verified.
   - The one-time beneficiary link contains full bank details, but the docs do not define how the payroll approver receives or authenticates to it.

   Self-entered names could make the own-account check meaningless, an ineligible person could enrol, and a leaked beneficiary URL could expose account details.

   **Exact fix:** before Phase 1, document:
   - the authoritative legal-name source and normalization/mismatch process;
   - a G-L3-approved eligibility mechanism, such as a signed eligibility token or minimal employer file, including updates, leavers, provenance and retention;
   - beneficiary disclosure inside an MFA-authenticated payroll session with step-up authentication, short expiry, one view, no sensitive URL parameter, no caching, and audit logging.

8. **Major — `04-architecture.md`, “5. Logical data model,” “6. Proposed API surface,” “7. Monthly award computation,” and “13. Architecture decision records”; `06-money-flow-and-ledger.md`, “4. The high-water-mark reward rule,” “6. The award current-state model,” “7. Signed ledger entries and corrections,” “8. Reconciliation invariants,” and “9. Payroll file and status file”**

   The proposed model cannot yet implement the stated ledger safely:
   - It has no explicit account-segment, employer-credit/reversal or old-account-transfer records needed by the account-change and reversal examples.
   - P-Bank has no status-upload idempotency rule, although P-Provider is given one.
   - A failed award line can be linked to an old file and a retry file, but the per-file invariant does not distinguish the one liability from multiple payout attempts.
   - Repeated file generation and repeated status uploads have no defined deduplication behavior.
   - The text says nothing is edited in place, while `AWARDLINE.state` is modeled as mutable without explaining whether it is a projection.
   - ADR-01 says system failures can affect records but not money, even though a duplicate or incorrect payroll file can cause a wrong transfer.

   For example, replaying a credited status file could apply a transition twice, while restoring pre-approval state could regenerate and repay the same liability.

   **Exact fix:** model one immutable award liability with separate payout attempts/file-line records. Add unique idempotency keys for file generation, file line, status-file hash and bank reference. Allow only one active immutable file version per employer and run. Add account segments and actual credit/reversal records. Define `AWARDLINE.state` as a derived current-state projection over append-only events, or remove the mutable field. Rewrite ADR-01 to acknowledge payment-instruction risk.

9. **Major — `04-architecture.md`, “2. System context,” “3. Container view,” and “14. Gaps and open items”; `05-security-privacy.md`, “4. Data-flow map”; `07-pilot-and-analytics.md`, “1.7 Controlling estimand and analysis” and “2.3 Analytics event taxonomy”**

   Product analytics and research processing are not covered by a complete data flow. The event stream includes eligibility outcomes, account changes, award types, drawdowns and milestones, but no destination, processing location, retention period, deletion behavior or access roles are defined. The consumer waiting list is also absent from the data map.

   The claimed analytics blinding is ineffective because `award_type` reveals participation, starter and match arms. Separately, the statistician must run row-level regression, imputation and Lee-bound analysis, but the architecture only shows the statistician sending allocations and says there is no row-level download. No secure analysis route or named steward exists.

   **Exact fix:** add product analytics and waiting-list rows to the data-flow and retention tables, including whether analytics is first-party, its location, purpose, access, consent basis, deletion and vendor. Remove unnecessary eligibility reason detail. Restrict award-derived events to ledger/research roles rather than reviewer dashboards. Define the data steward and a controlled research workspace where approved code runs against row-level pseudonymous data and only reviewed aggregate outputs leave.

10. **Major — `02-features.md`, “P4. Suppressed totals report”; `04-architecture.md`, “4.7 Reporting with suppression”; `07-pilot-and-analytics.md`, “2.4 Employer reporting”**

    A minimum cell size of 25 alone does not prevent differencing. Complementary suppression is only a proposal, and no rule covers repeated monthly reports, changing cohorts or overlapping filters.

    For example, comparing a cell of 25 with the next month’s cell of 26 can reveal the new participant’s milestone or submission status when payroll already knows who joined.

    **Exact fix:** define a fixed employer-report schema before build. Include fixed cohorts and time buckets, complementary suppression, restrictions on overlapping cuts, protection against month-to-month differencing and tests for derivability. Specify whether “total awards” means counts or rupee totals and which roles can see each. Make the final controls part of G-L3 rather than an optional proposal.

11. **Major — `02-features.md`, “E9. Settings, privacy and recovery”; `03-user-journeys.md`, “3e. Downloading or deleting data”; `05-security-privacy.md`, “4. Data-flow map” and “11. Privacy-by-design controls”; `07-pilot-and-analytics.md`, “1.2 Arms” and “1.13 Ethics”**

    Research withdrawal has incompatible meanings. One document says it stops future collection, another says it ends research use, while the retention design keeps pseudonymised research data for the approved period. Arm A payment is conditioned on not withdrawing, but the docs do not define when the payment becomes “due.”

    If someone withdraws before T_3, operations cannot tell whether previously collected data remains analyzable, must be deleted, or whether the ₹1,000 is payable.

    **Exact fix:** obtain an ethics and G-L3 decision covering future collection, use and deletion of previously collected data, linkage-key handling, the exact point when participation payment becomes due, and the effect of employer departure versus research withdrawal. Put the same rule in consent copy, the state model, support scripts and retention jobs. This is **uncertain** and must not be inferred from the current text.

12. **Major — `04-architecture.md`, “9. Deployment and environments” and “10. Non-functional requirements”; `06-money-flow-and-ledger.md`, “8. Reconciliation invariants”**

    The proposed RPO of “under 24 hours” is unsafe for a system that generates payment instructions. A restore could lose an approved file or credited status and then regenerate or retry it. Append-only records do not help if the records themselves are outside the recovery point.

    The diagrams also show backups for PostgreSQL and object storage but do not clearly state how research and audit stores are protected, despite the retention table saying backups cover everything in the company’s stores.

    **Exact fix:** require point-in-time recovery and durable transaction logging for award, file and status records, with an RPO close to zero for payment state. Require reconciliation against employer and bank records before file generation resumes after restore. Define backup or native-durability coverage separately for operational, research, audit and tester data so retention and deletion rules remain enforceable.

13. **Major — `05-security-privacy.md`, “9. Incident plan”**

    The Mermaid diagram makes regulator and user notification part of the Sev 1 branch only. A Sev 2 privacy-wall breach or vendor breach can also be reportable, even though the surrounding text says notification depends on the applicable rules.

    An incident responder following the diagram could contain a vendor breach without assessing CERT-In, Data Protection Board or affected-user notification.

    **Exact fix:** move reportability assessment outside the severity branches. Every incident should be assessed against legal and DPA criteria after containment, with notification paths selected from that assessment. Keep all unverified deadlines tagged **[assumption — verify]**.

14. **Major — `01-product-overview.md`, “2.1 Launch order,” “2.2 Segment and ideal customer,” and “3.1 Positioning”**

    The overview says the first “2–3” employer pilots supply users, while G0 requires three efficacy employers plus a reserve. It also presents “200–2,000 staff” as the decided employer segment, although plan v3 sets no such total-headcount band and requires at least 400 HR-verifiable tenure-eligible invitees per efficacy employer.

    Sales could qualify a 200-person firm that cannot meet the invitation commitment or stop after two pilots.

    **Exact fix:** state “three P-Bank efficacy employers plus a reserve fourth” throughout launch material. Replace the 200–2,000 band with the approved operational criteria. If a broader future employer band is retained, label it **Proposed (not yet decided)** and separate it from G0 qualification.

15. **Major — `README.md`, “How these docs were made”**

    The repository documentation attributes the work and review to writer agents and a named model. That violates the binding no-AI-attribution rule and adds no product information.

    **Exact fix:** remove the section. If provenance is needed, state only that the documents derive from approved plan v3 and list the approval date.

16. **Minor — `README.md`, “Key terms”; `07-pilot-and-analytics.md`, “2.2 KPI definitions”; `06-money-flow-and-ledger.md`, “4. The high-water-mark reward rule”**

    The README defines `H` as the highest adjusted balance “already rewarded.” `H` is the highest observed adjusted balance, including growth above the cap that received no additional payment. The analytics table also calls previous-cycle balance change `G`, although formal `G_k` is measured against `H`.

    In the ₹5,000 lump-sum example, only ₹500 is paid, but `H` becomes ₹5,000. The current wording can lead an engineer to set `H` only at the rewarded amount.

    **Exact fix:** define `H` as “the highest adjusted balance observed at an accepted cutoff.” Rename the analytics previous-cycle measure to `ΔAB` and reserve `G_k` for `AB(T_k) − H_{k−1}`.

17. **Minor — `01-product-overview.md`, “1. Vision and problem” and “3.2 How it compares”**

    “EPF and NPS are locked away” is an untagged regulatory simplification and is not universally accurate because permitted withdrawals differ. The Jar comparison also states a GST treatment without the required assumption tag or a verified source covering that claim.

    **Exact fix:** replace the retirement statement with a narrower, verified claim about on-demand liquidity, or tag it **[assumption — verify]**. Tag or source the GST claim, or remove it. Keep S5’s verified Online Gaming Act statement distinct from claims about how that law applies.

18. **Minor — `01-product-overview.md`, “6.1 North star”; `02-features.md`, “E7. Progress and streak”; `03-user-journeys.md`, “2. Employee: the monthly payday loop” and “UX and copy principles”; `07-pilot-and-analytics.md`, “2.1 North star” and “2.2 KPI definitions”**

    The north star itself is presented as adopted even though plan v3 does not decide it; only one definition beneath it is marked proposed. The UI streak also updates on a self-reported `Done` in one journey, while other docs require accepted evidence for a verified streak. “Early non-emergency withdrawals” would require classifying why a withdrawal occurred, contrary to the commitment never to question withdrawals.

    **Exact fix:** mark the entire north-star and streak definitions **Proposed (not yet decided)**. Separate a self-reported UI habit streak from a verified analytics metric. Remove the “non-emergency withdrawal” metric or replace it with a general voluntary survey that is not tied to a detected withdrawal.

19. **Minor — `02-features.md`, “E8. Lessons and scripted coach”; `03-user-journeys.md`, “1. Employee onboarding,” “5b. Monthly file, status and reconciliation,” and “UX and copy principles”; `05-security-privacy.md`, “2.1 Authentication”**

    Several smaller statements conflict:
    - Quiet hours are proposed as 21:00–09:00 in one doc and 22:00–08:00 in another.
    - The onboarding goal says “in one sitting,” but manual baseline review introduces an asynchronous wait.
    - The payroll diagram says successful reconciliation means all lines are credited, although `pending`, `failed_retry_due` and `alt_account_required` can reconcile correctly.
    - User copy says Finance 101 never asks for an OTP, while the security doc calls the app’s own login code a one-time code/OTP exception.

    **Exact fix:** leave quiet-hour times unset until decided; describe onboarding as resumable after review; change the reconciliation node to “states reconciled and next file unblocked”; and use consistent anti-phishing copy: Finance 101 may ask for its login code only inside the app, while support never asks for it and the company never asks for a bank or UPI OTP, PIN or password.

The exact covenant wording, P-Bank/P-Slip/P-Provider restrictions, high-water formulas and worked examples, award-state list, invitation and cash figures, and the efficacy CI rule are otherwise carried over accurately.

## Ordered fixes

1. Amend plan v3 so the Phase 3 outcome table is exhaustive and safety events override Go or extension.
2. Establish one employer access matrix and remove all claims that HR or the employer sees either no individuals or unrestricted enrolment lists.
3. Resolve the participation-payment design at G-S, make it configurable by arm, and fund both possible cases.
4. Correct the Phase 1 sequence and duration, including the Gantt and full pre-enrolment gate.
5. Resolve employer payday versus user reminder day, and define account-change handling for every payment state.
6. Specify authoritative name, tenure-verification and secure beneficiary-disclosure flows.
7. Add award-liability versus payout-attempt modeling, P-Bank idempotency and restore-safe reconciliation.
8. Complete analytics, waiting-list and research data flows, including retention, controlled analysis and steward ownership.
9. Add differencing-resistant employer reporting and consistent research-withdrawal semantics.
10. Correct incident reportability logic and payment-ledger recovery objectives.
11. Remove unapproved ICP, north-star and streak decisions or label them Proposed.
12. Remove AI attribution, fix untagged regulatory claims and reconcile the remaining diagram and copy inconsistencies.

VERDICT: CHANGES_REQUESTED
