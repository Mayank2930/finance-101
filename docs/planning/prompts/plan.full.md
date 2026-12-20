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

# SOL ROUND-2 CRITIQUE (detail behind the required outputs)
## Round-1 finding status

- **Competitor baseline (major): RESOLVED.** Section 1 updates Jar and Fi and no longer draws unsupported conclusions from Fi’s exit.
- **SEBI advice boundary (major): PARTLY.** Sections 2 and 6 add a written opinion and reviewed scripts, but the allowed input/output matrix for each coaching use case is still missing.
- **Account Aggregator integration (major): RESOLVED for the MVP.** AA is deferred, and Section 6 correctly states that a partner contract does not automatically unlock the data.
- **Money and reward flow (blocker): PARTLY.** The summary adopts a deterministic employer contribution into a user-owned account, but the verification, payout, reconciliation, reversal, tax and dispute flows remain undefined.
- **Gaming, lottery and chit analysis (major): RESOLVED.** Section 4 now uses mechanism-specific prohibitions and removes entry fees, stakes, pools, random winners and variable prizes.
- **DPDP implementation (major): PARTLY.** The summary adds a privacy impact assessment, on-device processing, no model training and cohort thresholds, but lacks retention, erasure, processor, breach-response and audit requirements.
- **SMS and WhatsApp dependencies (major): RESOLVED for the MVP.** Both are deferred, and the first-party app is now the base product.
- **Reward taxation (minor): PARTLY.** The inaccurate blanket tax statement is gone, but the employer match still lacks a tax and employment-treatment memo.
- **Employer matching as an unvalidated USP (major): OPEN.** The summary now identifies this as the riskiest assumption, but there is still no signed, funded employer evidence.
- **Reward verification without sufficient data (blocker): PARTLY.** The design narrows eligibility to an externally verified contribution, but it does not identify the verification source or explain how reversals and duplicate events are handled.
- **Unit economics versus “nothing to sell” (major): PARTLY.** Subscription revenue and pass-through match funding are separated correctly, but there is no price, cost, sales-cycle, runway or contribution-margin model.
- **Coins weakening saving behaviour (major): RESOLVED.** Cash-equivalent coins, expiry and shrinking micro-rewards are removed from the pilot.
- **North-star metric (major): PARTLY.** The revised metric separates debt and excludes transfers and borrowing conceptually, but the MVP has no data capable of enforcing those exclusions.
- **Oversized MVP (major): PARTLY.** Section 2 makes a substantial cut, but the money rail, employer administration, support, security and causal experiment still exceed what is currently specified.
- **EPF and NPS as incumbents (major): RESOLVED.** Section 3 positions the product as a liquid emergency buffer rather than retirement saving.
- **Unsafe “safe to spend” feature (major): RESOLVED.** It is explicitly deferred.
- **Phishing and account takeover (major): PARTLY.** The OTP/PIN prohibition is useful, but secure recovery, support authentication, notification privacy and dispute handling are still missing.
- **Employer coercion and fairness (major): PARTLY.** Section 7 establishes voluntariness and reporting limits, but identity and match disclosures can still reveal participation, and contractual enforcement is unspecified.

## Strategic judgment on the hybrid

### Major — Section 7: the hybrid is a credible destination, but the wrong cold-start operating model

The one-account architecture is sensible: sponsorship can unlock a match, and employees can retain the account after leaving. The problem is attempting to operate consumer growth and enterprise sales concurrently.

This is not a marketplace with a strong network effect. Employers do not receive more value merely because unrelated consumers use the app, while consumers receive no monetary benefit until their employer signs. The company therefore inherits two cold starts rather than one.

**Failure scenario:** The company acquires 10,000 free users, pays for coaching, support and compliance, and receives hundreds of “Ask my employer” taps. Most taps contain no benefits-buyer introduction or budget authority. Employers still require a separate security, payroll, legal and procurement sale, so consumer growth produces cost without materially shortening the sales cycle.

**Suggested fix:** Preserve the hybrid architecture but launch as a **sequenced B2B2C company**:

1. Sell and operate employer-sponsored emergency-buffer pilots first.
2. Use participating employees as the first product cohort.
3. Give former employees a permanent, low-cost free continuation.
4. Keep public consumer access invite-only or limited to near-zero-marginal-cost features.
5. Open broad B2C distribution only after employer revenue, consumer retention and serving costs are known.

### Strongest alternative shape

The strongest alternative is an **employer-first emergency-buffer benefit**, not a broad consumer finance app:

- One narrowly defined employee population.
- One employer-funded match rule.
- One verified contribution destination.
- One 90-day outcome.
- A concierge employer administration layer before building integrations.
- A low-cost personal account that remains with the employee.

If employer demand fails but consumers demonstrate willingness to pay, the fallback should be a **transparent paid consumer subscription**, not commissions. Charging for software does not break the stated covenant against lending, investment and spend-linked revenue.

### Evidence that should choose the shape

Set decision thresholds before outreach. A defensible first gate would be three signed and funded pilots from approximately 20 qualified pitches made at the intended price and privacy terms. The exact threshold should reflect runway, but positive interviews and letters without committed money should not count.

| Evidence | What it decides |
|---|---|
| Signed, prepaid employer pilots at the intended subscription and match budget | Whether employer demand is real |
| Employee enrolment and completion after seeing the full privacy disclosure | Whether employees trust an employer-sponsored finance product |
| A controlled reminders-only versus reminders-plus-match comparison | Whether the match creates incremental retained saving |
| Renewal or expansion at the end of the pilot | Whether the employer sees durable value |
| Employer contribution margin after sales, support, administration and compliance | Whether B2B2C can finance the company |
| Retention, savings behaviour and marginal cost in a small unsponsored cohort | Whether a free consumer side has standalone value |
| Qualified employer introductions and resulting signed revenue per consumer user | Whether B2C genuinely lowers enterprise acquisition cost |
| Consumer willingness to pay for premium coaching | Whether paid B2C is a viable fallback |

A broad free hybrid is justified only if the expected gross profit from attributable employer introductions or consumer subscriptions exceeds the acquisition and lifetime serving cost of free users.

## Cold-start economics

### Blocker — Section 7: there is no financing bridge between free-user costs and employer revenue

“Nothing to sell” is survivable. An unrestricted free app with costly chat and support is not automatically survivable.

**Failure scenario:** Employer procurement takes nine months. During that period, free-user growth raises LLM, messaging and support costs. The company either runs out of runway, reduces safety and support, or introduces financial-product and brand commissions that contradict its trust promise.

**Suggested changes that preserve the covenant:**

- Make the permanent free core deterministic and cheap: goal setup, reviewed lessons, scripted payday flows, local calculations and push notifications.
- Do not provide unlimited free-form LLM chat. Sponsored employers or a transparent consumer subscription can fund high-cost coaching.
- Do not use paid consumer acquisition until the free-user lifetime economics are measured.
- Charge employers separately for implementation and the recurring service, with a minimum contract value. Keep the match budget outside revenue and fully funded through payroll or an authorized provider before any match is promised.
- Seek paid design partners rather than free pilots. A discounted pilot can still require committed subscription and match money.
- Finance the pre-revenue period explicitly through founder capital, equity or grants. Do not hide it behind an assumption that future employer revenue will cover current consumer growth.
- Model cash timing as well as accounting margin. Employer payment terms can create a cash shortfall even if an annual contract is profitable.

The summary should define the covenant more precisely:

> Revenue comes only from transparent employer or consumer service fees. We do not sell user data or attention, and we receive no lending, investment, insurance, adviser-referral or spending-linked commission.

That wording permits a paid consumer tier without weakening trust.

## Go-to-market sequence

### Major — Section 7: employers should precede 10,000 unsponsored consumers

A small number of consumer usability testers can come first. The first commercial milestone should still be funded employers, not consumer scale.

**Failure scenario:** The team treats 10,000 downloads as traction. Retention is weak without a match, the users are not representative of any employer’s workforce, and their anonymised outcomes do not persuade benefits buyers. The company has usage but no validated payer.

**Recommended sequence:**

1. **Discovery:** Test prototypes with a small employee cohort and pitch about 20 qualified HR or benefits buyers using an actual price, match rule, privacy design and tax assumptions.
2. **Commitment:** Secure two or three signed, funded design partners before building the full employee and employer workflows.
3. **Pilot:** Run the first 90-day cohorts through those employers. The employees become the initial users.
4. **Repeatability:** Reach ten paying employers through founder-led direct sales and referrals from successful pilots.
5. **Consumer expansion:** Pursue 10,000 unsponsored users only after renewal, contribution margin, standalone retention and serving-cost gates are met.

The first ten employers should come through direct selling. Payroll and benefits platforms are potential later channels, but they are unlikely to resell an unproven product. The company also needs a narrower initial employer profile. “Startups and mid-size firms” is not yet an ICP; firm size, employee profile, payroll setup, benefits owner, budget source and procurement requirements need definition.

The “Ask my employer” feature should generate an employee-controlled introduction or shareable sponsorship pack. A company name alone is not a warm lead, and sales must not identify the employee to HR without explicit consent.

## Other unresolved or overconfident points

### Blocker — Sections 2, 4 and 7: the match flow is not executable

“Paid straight into the employee’s own account” does not identify who observes the qualifying contribution or instructs the employer payment.

**Failure scenario:** An employee completes a transfer, but the app receives no authenticated confirmation. A retry creates two events, a reversed transfer is still matched, or a legitimate saver receives nothing. HR, payroll and the app each believe another party owns the dispute.

**Suggested fix:** Produce an entity-by-entity sequence covering the nominated account, contribution signal, eligibility calculation, employer authorization, payout provider, idempotency, reversals, reconciliation, leavers, failed payments, complaints and tax reporting. Obtain legal and tax approval before product development.

### Blocker — Sections 2 and 5: the north star cannot be measured with the proposed MVP data

The MVP defers SMS, statements and AA, yet the metric claims to identify liquid balances, 90-day retention, transfers from other accounts, borrowed money and months of expenses.

**Failure scenario:** A user moves existing money into the nominated account or uses a short-term loan. The app records emergency-fund growth even though net liquidity did not improve.

**Suggested fix:** Either obtain a legally valid, externally authenticated signal from one nominated account or narrow the pilot claim to verified contributions and observable balance retention. Treat net financial improvement as a research outcome until adequate data exists.

### Major — Section 7 “Proof”: free-consumer outcomes are not causal employer evidence

Self-selected consumer users are likely to be more motivated than an average workforce, and their free experience excludes the employer match being sold.

**Failure scenario:** A sales deck claims that 35% of free users built a buffer. An employer pilots the product across a workforce with different income and motivation, and the outcome does not reproduce.

**Suggested fix:** Use consumer data for product discovery, not efficacy claims. Employer evidence should come from a pre-specified workforce pilot with a credible comparison group and separate reporting of user contributions and employer money.

### Major — Sections 2 and 7: the summary still lacks one initial segment

The MVP says “one segment,” while the hybrid accepts anyone over 18 and targets employees across startups and mid-size firms.

**Failure scenario:** Product copy, language, payday logic, support and employer positioning are generalized across first-job salaried workers, irregular earners and senior staff. None sees a product designed for their situation.

**Suggested fix:** Select one employee persona and one employer ICP for the pilot. Broaden only after the first cohort renews.

### Major — Section 7 “Wall”: the employer privacy promise is internally inconsistent

An employer that receives employee identity and match amount necessarily learns participation and some qualifying behaviour. That conflicts with the broader statement that the employer never sees engagement.

**Failure scenario:** A manager receives a payroll match file and identifies the only team member who did not participate. The company technically withheld balances but still exposed financial-wellness participation.

**Suggested fix:** State exactly what each employer role can know. Separate eligibility, payroll and management access; prohibit manager-level data; use minimum cohorts; record employee consent; and put the limits in employer contracts and audit logs.

### Major — Sections 3 and 4: the match may be regressive

Employees with the least disposable income may be least able to make a qualifying contribution.

**Failure scenario:** Better-paid workers capture most of the employer budget, while financially vulnerable employees receive no benefit because they cannot temporarily spare the required amount.

**Suggested fix:** Test participation and benefit distribution by income band. Consider a low qualifying threshold or a universal starter contribution followed by a capped match, subject to tax and employment advice.

### Major — Sections 4 and 6: tax, payroll and employment treatment remains absent

The summary covers financial regulation but not how an employer contribution is classified for payroll, withholding, benefits and employment purposes.

**Failure scenario:** A signed employer discovers that the match is taxable compensation or creates unexpected payroll administration. The pilot is delayed or its budget no longer supports the advertised amount.

**Suggested fix:** Obtain a written India tax and employment memo for the exact payer, recipient, account type, contribution rule and reporting flow before quoting pilot prices.

### Major — Sections 2, 6 and 7: privacy work is not yet a security or procurement plan

A DPDP impact assessment alone will not satisfy an employer handling employee financial information.

**Failure scenario:** A funded pilot reaches procurement and stalls because the company lacks retention schedules, processor contracts, incident response, access controls, recovery procedures or a security assessment.

**Suggested fix:** Add a data map, retention and deletion schedule, processor register, threat model, authentication and recovery design, incident plan, support-verification process, audit logging and an employer security pack.

### Major — Sections 3, 4 and 7: later roadmap items weaken the revenue covenant

Brand-funded vouchers and adviser sessions reopen spend-linked revenue and regulated-advice questions.

**Failure scenario:** Growth slows, so the company accepts a grocery campaign paid per redemption or an adviser referral fee. Users can no longer tell whether recommendations serve their savings goal or the sponsor.

**Suggested fix:** Remove brand-funded rewards from the committed roadmap. Any adviser access should use a properly responsible regulated provider and generate no referral commission. Changing the covenant later should require an explicit founder decision rather than a routine feature review.

### Major — Sections 2 and 7: the MVP coach is inconsistently defined

Section 2 defers free-form personalised AI, while Section 7 discusses capped free AI chat.

**Failure scenario:** Marketing promises an AI coach, but the MVP provides scripts and disappoints users. Alternatively, the team ships free-form chat and recreates the advice, privacy and cost risks the MVP cut was meant to avoid.

**Suggested fix:** Define the MVP coach as reviewed deterministic flows with constrained user choices. Do not advertise free-form financial chat until its regulatory controls and unit economics are established.

### Major — Section 5: “held for 90 days” can classify successful emergency use as failure

Emergency funds exist to be used when an emergency occurs. Determining whether a withdrawal was a “real” emergency is intrusive and subjective.

**Failure scenario:** A user builds a buffer, uses it for urgent medical care and avoids high-cost borrowing. The north star drops, or the user is asked to justify the withdrawal.

**Suggested fix:** Separate buffer creation, time available, drawdown and rebuilding. Ask about avoided borrowing only as optional research. Never disclose withdrawal reasons to employers or condition a match on the app judging the emergency.

### Major — Sections 1 and 4: evidence is presented more confidently than its source trail supports

The summary contains precise legal, platform and competitor claims but no source appendix. The H&R Block result also comes from a materially different country and savings moment.

**Failure scenario:** The company sizes an Indian payroll match from a US tax-refund experiment or designs around a platform policy that has changed since the spot check.

**Suggested fix:** Add sources, publication dates, access dates and confidence labels. Treat cross-market behavioural evidence as a hypothesis and recheck platform and legal claims before each launch decision.

### Minor — Section 7: global readiness is premature

**Failure scenario:** The team builds interchangeable currencies, rails and reward engines before proving one Indian funds flow, delaying the employer pilot.

**Suggested fix:** Build specifically for India while keeping basic boundaries around currency formatting and payment adapters. Do not spend roadmap capacity on another market before India has repeatable demand.

## Top founder decisions and next steps

1. **Change the launch sequence:** keep the one-account hybrid architecture, but operate B2B2C-first and postpone broad free-consumer acquisition.
2. **Set the employer demand gate:** choose the target price, match design and stopping rule, then seek signed and funded pilots from a defined set of qualified employers.
3. **Lock the executable architecture:** specify the nominated account, verification signal, payer, payout rail, reconciliation, privacy, tax and dispute responsibilities.
4. **Pre-register the pilot:** choose one employee segment, one employer ICP, a reminders-only comparison, observable 30/90-day outcomes and rules for separating user savings from employer money.
5. **Approve the economic covenant and model:** employer and optional consumer service fees only, match money separate, no product/data/spending commissions, and hard limits on free-user acquisition and serving cost.

VERDICT: CHANGES_REQUESTED
