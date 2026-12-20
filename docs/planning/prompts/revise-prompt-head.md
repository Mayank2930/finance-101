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

