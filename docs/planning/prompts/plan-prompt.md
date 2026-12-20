You are the PLANNER for a standalone startup product (no link to GiftBrandz or this repo's code; ignore the codebase and the
`path:line` rule — cite sections of the exploration summary instead). Work from the exploration summary below, which records
the founders' confirmed decisions. Where you rely on your own knowledge of Indian law, platforms or markets, tag it
**[assumption — verify]**; never invent statute sections, API names, prices or partner names as facts.

## Product in one line
An India-first "Personal Finance 101" savings coach. One personal account per user; employers sponsor their staff with a
subscription and a fixed match into the employee's own bank account. Launch employer-first; consumer app invite-only.
First segment: first-job salaried staff (0–3 yrs) at tech/services firms of 200–2,000 employees. Revenue: transparent
service fees only. Go/no-go gate: 3 signed, prepaid pilots from ~20 qualified pitches.

## Produce a plan document (Markdown, ~3,000–4,000 words) with these sections

1. **Phases with exit criteria.** At minimum: Phase 0 Foundations & demand test (no product code; legal/tax memos, pricing,
   pitch, pilot pre-registration, the demand gate); Phase 1 Pilot MVP build; Phase 2 Pilot run (90 days); Phase 3 Decide &
   scale. For each step: what, why, risk, effort (S/M/L), owner type (founder / product / engineering / legal-tax / vendor),
   and what this company controls vs what depends on third parties. Give rough calendar weeks.
2. **The six required planning outputs** — draft each as far as possible now, marking gaps:
   a. **Money flow by party**: nominated user-owned account → contribution signal (what verifies it in the MVP without
      AA/SMS — e.g. user-confirmed UPI transfer + a proof the pilot can actually obtain) → eligibility → employer approval →
      payout (payroll vs an authorised payout provider) → reconciliation. Cover duplicates/idempotency, reversals, leavers,
      failed payments, disputes, tax reporting. A sequence table is fine. State what must be true legally at each step.
   b. **Memos to commission**: SEBI coaching matrix (draft the allowed inputs/outputs per MVP use case: green/amber/red),
      tax & employment treatment of the match (list the questions for the tax adviser), DPDP plan (data map, retention,
      erasure, processors, consent, breach response).
   c. **Security & procurement pack** contents an HR/IT buyer will ask for, and the minimum to have before pilot 1.
   d. **Economic model**: the variables, a worked example with clearly labelled assumed numbers (price per employee per
      month, implementation fee, cost to serve, sales cycle, runway), contribution margin, and cash timing. Show the
      break-even employer count. Keep match money outside revenue.
   e. **Pre-registered pilot design**: population, randomisation or comparison (reminders-only vs reminders+match),
      starter contribution + capped match variant, primary/secondary outcomes at 30/90 days, sample-size reasoning,
      stopping rules, ethics/consent, what is reported to the employer (aggregate, minimum cohort).
   f. **Sources appendix** template and the list of claims in the summary that must be re-verified before launch.
3. **MVP product spec (Phase 1)** — screens/flows for the employee app (onboarding, nominate account, goal jar, payday
   nudge → user-confirmed transfer, progress milestones, scripted lessons, settings/privacy/delete), the employer admin
   (concierge first: what is manual vs built), and what is explicitly out of scope. Keep it buildable by a small team in
   8–10 weeks; say if it isn't.
4. **Technical architecture outline** — components, data stores, where on-device processing applies, integration points
   (UPI intent/deep link, push, payout provider, payroll file), security baseline, observability. Name technology
   choices only as options with trade-offs; the founders have not chosen a stack.
5. **Team & budget shape** — the minimum team per phase and the external advisers to retain.
6. **Risk register** — top 10 risks with likelihood, impact, mitigation, owner, and the kill criteria.
7. **Open decisions for the founders** — only the ones the plan cannot proceed without.

# EXPLORATION SUMMARY (source of truth for decisions)
