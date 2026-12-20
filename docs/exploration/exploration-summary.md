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
