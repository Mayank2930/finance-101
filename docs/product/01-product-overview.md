# Finance 101: product overview

Purpose: explain what Finance 101 (working name) is, who it serves, how it makes money, how rewards work, and what it will never do.

Source: plan v3 §0.1, §1 (Phase 0–3), §2a, §2b, §2c, §2e, §2f, §3, §6; exploration summary §1, §3, §4, §5, §7, §8 (§8 overrides earlier sections; plan v3 wins on any conflict).

---

## 1. Vision and problem

**Vision.** Every young salaried worker in India has a first emergency fund of their own, in their own bank account, built one payday at a time.

**The problem.** People in their first job are paid once a month, and the money is gone before the month ends. UPI makes small spending effortless. Many also send money home. When a surprise cost lands (a phone repair, a medical bill, a gap between jobs), they have no buffer. The usual answers are an instant-loan app, a credit card balance or a family loan.

The tools on offer do not fix this well:
- **Retirement savings** like EPF and NPS aren't designed for on-demand emergency use **[assumption — verify]**, so Finance 101 is framed as *liquid emergency money*, never retirement (exploration summary §3).
- **Consumer saving apps** that grew fast mostly earn money from something else: gold spreads, lending, or referrals. That pulls them away from plain saving (exploration summary §1).
- **New-account neobanks** ask people to move their money to a new place. Fi's wind-down in 2026 showed the risk of that model (plan v3 §2g, S1).

**What Finance 101 does.** It is a scripted savings coach. On payday it asks the user to move an amount they chose into a savings account in their own name. Their employer adds a match on real growth in that account. The money never leaves the user's own bank account, and the company never holds it (plan v3 §2a).

**The research question.** The first product is also a pre-registered study. It asks whether an employer match on top of reminders makes more people build a first buffer of at least ₹1,500 over three paydays (plan v3 §2f). The commercial case depends on the answer. See [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

## 2. Who it is for

### 2.1 Launch order: employer-first

Finance 101 is one app with two ways in (exploration summary §7). Round 2 set the order (exploration summary §8, confirmed 2026-12-19):

1. **Employer-first.** Three P-Bank efficacy employers plus a reserve fourth supply the first users. All must be signed (the reserve signed or with a dated decision) before any build starts (G0, plan v3 §1).
2. **Consumer app invite-only.** The consumer side stays invite-only and cheap to run until employer revenue, retention and cost to serve are known. Public consumer sign-up is out of the MVP (plan v3 §3).
3. **Paid consumer tier as a fallback only**, under the revenue covenant (service fees only). Plan v3 tests it only if the match model stops and retention supports it (plan v3 §1, Phase 3).

Invitees who do not qualify get a polite decline and can join a waiting list for a later consumer launch. They do not get a free app in the MVP (plan v3 §2f, §6). Leavers are different: someone who leaves their employer keeps their account free; only the match stops, and the employer link is removed 90 days later (plan v3 §2a).

### 2.2 Segment and ideal customer

| | Definition | Source |
|---|---|---|
| **End user** | First-job salaried staff: current-employer tenure of 3 years or less (HR-verified) and self-attested total full-time experience of 3 years or less; aged 18+; holds a savings account in their own name that is not the salary account | Plan v3 §2f, §6 |
| **Efficacy-pilot employer (G0 qualification)** | A tech or services firm with monthly payroll, a fixed payroll input cut-off, a named benefits owner, and at least 400 HR-verifiable staff with 3 years' tenure or less, so it can send at least 400 invitations | Plan v3 step 0.2, §2f |
| **Post-pilot sales segment** | Proposed (not yet decided; founders decide after Phase 3): tech or services firms with 200–2,000 staff, the exploration-era target. This is not a G0 qualification rule; a firm below about 800 staff is unlikely to meet the 400-invitation minimum | Exploration summary §8 |

If about half of staff have 3 years' tenure or less **[assumption — verify]**, the 400-invitation minimum needs roughly 800 staff. Three employers together need about 3,860 staff (plan v3 §2f). One large firm and two mid-sized ones works.

The second-account rule is a research rule only. The pilot reports the share of invitees it excludes (plan v3 §2f).

### 2.3 Personas

These personas are illustrative. The employee persona is adapted from the exploration (exploration-product §1). The two employer personas follow the roles in plan v3 §2a and §3.

**Riya, 23, Employee.** Eight months into her first job at a 1,500-person IT services firm. Take-home of about ₹35,000, of which she sends ₹8,000 home. She hits zero by the 25th most months. She has a second savings account from college that she barely uses.
- *Job to be done:* stop running out before payday, and have something put aside for a surprise.
- *Fears:* that HR will see her finances; that the app will push loans or investments; that saving money means she can't touch it.
- *Moment of truth:* the 48 hours after salary lands.
- *What Finance 101 gives her:* a payday nudge with three buttons, a fund she can name, a match from her employer on real growth, and a clear screen saying what her employer sees and never sees.

**Priya, 34, Programme owner (HR).** Benefits lead at the same firm. Owns the wellness budget and the employee-experience survey. Attrition among first-year staff is a known problem.
- *Job to be done:* offer a benefit that new joiners notice and value, with a clean privacy story and no admin burden on her team.
- *Fears:* being blamed for a data leak; a programme that managers misuse; a benefit that looks like a loan product.
- *What Finance 101 gives her:* an employer portal with suppressed aggregate reports only (fixed schema, minimum cell size 25), a generic invite to send, and a report at the end of the pilot. She never sees who enrolled.

**Vikram, 41, Payroll approver.** Payroll and finance manager. Runs the monthly payroll against a fixed input cut-off.
- *Job to be done:* pay what is owed, on time, with an audit trail, and nothing that breaks the payroll run.
- *Fears:* files sent by email; account numbers sitting on shared drives; unclear tax treatment; surprise costs.
- *What Finance 101 gives him:* a once-only beneficiary set-up, a monthly file of beneficiary references and gross amounts generated on demand through a 48-hour single-use link, and a status-file upload that we reconcile (plan v3 §2d).

Two internal roles also appear across the docs: the **Ops reviewer**, who checks statement evidence, and **Support**, who answers disputes and runs recovery. See [03-user-journeys.md](03-user-journeys.md).

## 3. The offer and USP

**One line:** "Build your first emergency fund; your company adds a fixed match; the money never leaves your account." (exploration summary §3)

What makes it different:

1. **The employer pays, the user keeps.** The employer funds the match and pays our service fee. The user's money stays in a savings account in their own name. The company never holds user money (plan v3 §2a).
2. **Nothing to sell.** No lending, investment, insurance, adviser-referral or spending-linked commission (the covenant, §4 below). There is no product we are trying to move the user towards.
3. **Rewards only for real growth.** The match is paid only on growth above a high-water mark, checked against bank-generated statements. The same rupee can't earn twice (plan v3 §2b).
4. **A privacy wall with one access statement** (plan v3 §2d, §2f; exploration summary §7):
   - **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
   - **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus a one-time account number and IFSC at beneficiary set-up.
   - **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.
5. **A coach that can't overstep.** The MVP coach is scripted flows with fixed buttons. No free text reaches any model, so it cannot drift into investment advice (plan v3 §2c).

### 3.1 Positioning

```mermaid
mindmap
  root["Finance 101"]
    Who["Who it serves"]
      Emp["First-job staff, 0-3 years"]
      Firms["Three P-Bank efficacy employers plus a reserve"]
      HR["HR programme owner"]
      Pay["Payroll approver"]
    Value["What users get"]
      Nudge["Payday nudge with three buttons"]
      Jar["Named emergency fund"]
      Match["Employer match on growth"]
      Lessons["Short reviewed lessons"]
    Trust["Why they trust it"]
      Own["Money stays in their own account"]
      Wall["HR sees totals, payroll sees only what it pays"]
      NoSell["Nothing to sell, no commissions"]
      Script["Scripted coach, no free-form AI"]
    Money["How we earn"]
      Fee["Transparent employer service fee"]
      Fallback["Paid consumer tier as a fallback only"]
    Not["What we avoid"]
      NoChance["No chance-based rewards"]
      NoGuilt["No guilt or loss alerts"]
      NoHold["Never hold user money"]
```

### 3.2 How it compares

The lessons below come from the exploration's review of Indian and global apps. Market facts are carried from plan v3 §2g. Claims about Walnut, Money View, Mint, Cleo and Digit are listed in plan v3 §2g as unverified **[assumption — verify]** and must be rechecked before use in a pitch.

| App | What it does well | Where it falls short for our user | Ease-of-use lesson we take |
|---|---|---|---|
| **Jar** (India) | About 35M users and profitable (S3, S4). The core habit is a small daily save through UPI AutoPay | Saves into digital gold, with GST and a buy/sell spread **[assumption — verify]**; "spin" mechanics | Make the first save the last step of onboarding. Keep the habit a few seconds long |
| **Fi** (India) | Smart saving rules inside a neobank | Wound down banking on its platform in 2026; accounts moved to another bank (S1, S2) | Work on top of the account the user already has. Never ask them to move their money |
| **Walnut, Money View, Mint** (India) | Expense tracking from SMS | Pivoted to lending or shut down **[assumption — verify]** | Revenue from credit referrals pulls a savings app away from saving |
| **Cleo** (US/UK) | Chat coach with personality | Settlement with the FTC over cash advances and subscriptions **[assumption — verify]** | Personality helps. Fees that are hard to escape destroy trust |
| **Monzo Pots, Qapital** (UK/US) | Labelled pots; automatic rules | Not available in India; not employer-funded | Labelled money works. Let the user name the fund |
| **YNAB** (US) | Detailed budgeting | Categorising every transaction keeps only committed users | Don't make the user log spending |
| **Digit** (US) | Automatic saving | Automatic pulls caused bounced payments **[assumption — verify]** | The user confirms every move. Nothing is pulled automatically |

**Our position.** Jar owns the consumer habit loop, so a pure consumer coach is weak (exploration summary §3). Finance 101 competes on a different axis: employer money as the reward, the user's own account as the vault, and no conflict of interest in how we earn.

## 4. Business model

### 4.1 The revenue covenant

Plan v3 step 0.1 requires a board policy adopting this covenant word for word. It can change only by a recorded founder resolution:

> "Revenue comes only from transparent employer or consumer service fees. We never sell user data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission."

Everything below follows from it. Brand-funded vouchers and adviser referrals are off the roadmap; bringing back anything like them would need an explicit founder decision (exploration summary §4, §8).

### 4.2 Who pays for what

| Money | Who pays | Where it goes | Our revenue? |
|---|---|---|---|
| Service fee (annual contract) | Employer | Us | Yes |
| Pilot fee | Employer | Us | Yes |
| Match, starter, participation payments, tax and on-cost | Employer | Straight to the participant's nominated account under P-Bank, or through payroll | **No.** It never passes through our accounts (plan v3 §2e) |
| Paid consumer tier (fallback only) | Consumer | Us | Yes, if ever launched |

Before enrolment, every employer obligation to participants must be secured by a mechanism that regulatory and tax counsel approve, without the money passing through the company (plan v3 §2e). The company never pays participant amounts from its own funds. See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

### 4.3 Price and economics (modelling assumptions)

All figures are modelling assumptions in plan v3 §2e. No fixed price is shown to any prospect, and no contract is signed, before the pricing gate G-P closes (plan v3 §1).

- **Minimum annual contract value (ACV):** ₹15 lakh, covering up to 250 enrolled staff; ₹200 a month for each extra enrolled employee. The founder reconfirmed this floor on 2026-12-21 (plan v3 §6).
- **Pilot fee:** a ₹2 lakh hypothesis, tested at ₹1.5–3 lakh. Pilots run at an explicit subsidy; they buy evidence, not runway.
- **Employer's total yearly cost** at steady state: about ₹19.5–20.2 lakh, being the ACV plus an expected ₹4.5 lakh of match and on-cost.
- **Durable break-even:** about 30 employers if statement review is automated, 44 if it stays manual. The practical target is to automate review before about 25 employers.

Detail, sensitivity tables and the cash model sit with the delivery plan: see [08-delivery-roadmap.md](08-delivery-roadmap.md).

## 5. The reward system

### 5.1 Principles

- **Reward real growth, not activity.** Cash is paid only on balance growth checked against bank-generated evidence. Nothing gets cash value until the saving can be verified externally (exploration summary §4).
- **No chance.** No entry fee, stake, pooled money, random winner, spin or variable prize. The Online Gaming Act 2025 bans online money games (plan v3 §2g, S5); lottery and prize-chit laws are for counsel at G-L1 (plan v3 §2c).
- **Withdrawals are fine.** Using the fund in an emergency is success, not failure. Withdrawals are never questioned and never reverse an earned award (plan v3 §2b).
- **No guilt.** No loss alerts, no shaming copy, no late-night streak warnings. Nudges are checked against the 2023 dark-patterns guidelines at G-L1 (plan v3 §2c).
- **No rewards for spending.** No coins, vouchers or merchant offers (plan v3 §3 out of scope).

### 5.2 The employer match

The commercial package is match-only. The pilot has three award types: the match (arms B and C), the starter (arm C) and the participation payment (arm A by default, see §5.3).

The match is computed on the **adjusted balance (AB)**: the nominated account's balance minus employer credits identified on statements. The **high-water mark (H)** is the highest adjusted balance observed at an accepted cutoff, including growth above the cap that earned nothing extra. It starts at AB at the baseline and only rises (plan v3 §2b).

For each cycle k, at cutoff T_k:
- growth G_k = AB at T_k − H_{k−1}
- match = min(cap, 50% × max(0, G_k))
- H_k = max(H_{k−1}, AB at T_k)

What this means for the user:
- **Save steadily, earn steadily.** Saving ₹1,000 each cycle earns ₹500 each cycle at a ₹500 cap.
- **The same money can't earn twice.** If they withdraw ₹500 and later put it back, the put-back money earns nothing until the fund passes its previous high. The app explains this plainly.
- **Growth above the cap is not carried forward.** This keeps the employer's cost predictable. Carry-forward is an option the founders can add later.
- **The promise is gross.** The app shows "₹X from your employer, before tax". It shows an expected net figure only when payroll supplies an authoritative calculation (plan v3 §2a, §6).

### 5.3 Pilot arms

In the pilot, participants are randomised individually at A:B:C = 2:2:1 (plan v3 §2f):

| Arm | What they get |
|---|---|
| **A** | The app and payday reminders, plus a fixed participation payment of ₹1,000, paid in the first P-Bank run after T_3 whatever they saved, provided they haven't withdrawn from the research |
| **B** | The app and reminders, plus a 50% match on growth above H, capped at ₹500 a cycle. This is the default commercial package |
| **C** | B, plus a ₹500 starter in the first payroll after enrolment |

**Participation payment: arm A only is the default pending G-S and final registration.** The statistician and ethics reviewer may instead require the same payment in all arms, so eligibility is configurable per arm in the design. Employer budget ceiling at 250 enrolled (plan v3 §2e, §2f):
- arm A only: ₹3.5 lakh plus on-cost;
- all arms: ₹5.0 lakh plus on-cost.

**Research withdrawal and leavers.** Proposed (not yet decided; the ethics committee and G-L3 decide, and this remains uncertain): the participation payment becomes due at T_3 to arm A participants still randomised and not withdrawn on that date. Someone who withdraws from the research before T_3 is not paid it. Leaving the employer is not withdrawal from the research: a leaver keeps every earned award and any participation payment due, paid in final settlement (plan v3 §2a).

Arm C tests the regressive-match concern raised in round 2: lower earners may be unable to save and so get no match (exploration summary §8). Results are reported by pay band.

### 5.4 Non-cash progress

- **Milestones** at 1 month and 3 months of the user's essential costs.
- **A monthly payday streak** with one flex month every six months and no loss alerts (plan v3 §3). Plan v3 changes the exploration's weekly streak to monthly, to match monthly payroll. Proposed (not yet decided; product founder decides before build): this is a self-reported *habit streak* in the app, updated on the "Done" tap. It is separate from the *verified contribution* metric in §6, which uses accepted evidence only.
- A withdrawal gets "This is what it's for".

Tiers, coins, vouchers and referrals are out of the MVP (plan v3 §3). See the deferred roadmap in [02-features.md](02-features.md#9-later-roadmap-deferred-features).

## 6. North star and key metrics

### 6.1 North star

**Proposed (not yet decided).** Plan v3 does not set a north star; the product founder decides before build. The candidate, from exploration summary §5 and §8, is **participants with a verified contribution streak into their nominated account**, tracked as four stages:

```mermaid
flowchart LR
  Create["Buffer created"] --> Last["Buffer lasts"]
  Last --> Draw["Drawdown, an emergency use"]
  Draw --> Rebuild["Rebuilt above the previous high"]
  Rebuild --> Last
```

Only contributions shown on bank-generated evidence count. A drawdown is not a failure. Net financial improvement stays a research outcome until it can be verified.

Under this proposal, a "verified contribution" in a cycle means the cycle's accepted evidence shows a positive ΔAB (AB at T_k minus AB at T_{k−1}). It uses ΔAB, not G_k (which is reserved for AB at T_k minus H_{k−1}), so it measures behaviour rather than award eligibility. It never updates on the self-reported "Done" tap.

### 6.2 The research outcome

The registered primary outcome is separate from the north star (plan v3 §2f): **AB at T_3 minus AB at baseline is at least ₹1,500**, comparing arm B with arm A as an intention-to-treat risk difference. The threshold is to be confirmed from discovery data before registration. The efficacy rule (Go, Inconclusive, Effect ruled out) is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md). The Phase 3 business decision applies plan v3 §1 top to bottom, first match wins: Safety hold (checked first), Go, Inconclusive, Margin hold (Proposed default; founder to confirm), Stop. See [08-delivery-roadmap.md](08-delivery-roadmap.md).

### 6.3 Supporting metrics

| Metric | Why |
|---|---|
| Share of participants with any positive growth at T_1 | Early sign of habit (a registered secondary outcome) |
| Share reaching 1 month and 3 months of essential costs | Milestone progress |
| Payday nudge response: Move, Half, Skip, Done, It failed | Habit loop health |
| Drawdown and rebuild events | The fund being used as intended |
| Take-up and growth by pay band | Regressivity check |
| Evidence submission rate per cycle | Data quality and fairness of the comparison |

### 6.4 Guardrails and business metrics

- **Guardrails:** nudge opt-outs; complaints; any breach of the advice boundary; the share of participants who say they borrowed to save (10% or more goes to ethics review); credible reports of pressure to enrol (plan v3 §2f stopping rules).
- **Operational:** award lines wrong in a cycle (more than 2% pauses matches); review minutes per submission; tickets per participant; employer admin hours (plan v3 Phase 2, step 2.5).
- **Commercial:** qualified pitches to signatures; renewals at or above the minimum ACV; gross margin at the renewal price (Go requires at least 60%; below that with Go efficacy and 2 renewals, the outcome is Margin hold, plan v3 §1 Phase 3).

We do not track "non-emergency" withdrawals, because that would mean asking why someone withdrew. If withdrawal reasons are ever needed, they come from an optional periodic survey that is never triggered by a withdrawal (Proposed, not yet decided).

## 7. What we will never do

These are product commitments, drawn from plan v3 and the exploration summary. Several are also legal positions that counsel must confirm at the opinion gates.

1. **Never hold user money.** Employer money never enters our accounts. We never see a bank or UPI PIN or OTP (plan v3 §2a).
2. **Never earn from what users buy or borrow.** No lending, investment, insurance, adviser-referral or spending-linked commission. Never sell user data or attention (the covenant, plan v3 step 0.1).
3. **Never give investment advice.** No product picks, no naming a bank, fund or scheme, no risk profiling. Off-script questions get a fixed reply pointing to a SEBI-registered adviser, with no referral (plan v3 §2c).
4. **Never run free-form AI in the MVP.** No free text reaches any model (plan v3 §2c).
5. **Never use chance.** No lotteries, spins, prize draws or variable prizes (exploration summary §4; plan v3 §2c).
6. **Never use vouchers, referrals or coins** (plan v3 §3).
7. **Never widen employer access beyond the access statement in §3.** HR and managers get suppressed aggregate reports only; authorised payroll gets only what it needs to pay; no employer role ever sees balances, transactions, withdrawals, statements, debts or individual app usage. Sponsorship stays out of performance and management processes (plan v3 §2d, §2f; exploration summary §7).
8. **Never question a withdrawal,** or reverse an earned award because of one (plan v3 §2b).
9. **Never guilt or trick.** No loss alerts, no dark patterns, no nagging (plan v3 §3; exploration summary §1).
10. **Never ask for bank credentials.** "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." We never call users; support lives only in the app (plan v3 §2d).
11. **Never let an earned award lapse by default.** An award may lapse only if tax and employment counsel explicitly permit it for that award type, and only after the alternate-account and final-settlement routes are exhausted (plan v3 §2a).
12. **Never stop the pilot early because the match appears to be working** (plan v3 §2f).

## 8. Where to read next

- Feature specs and acceptance criteria: [02-features.md](02-features.md)
- Step-by-step journeys for each role: [03-user-journeys.md](03-user-journeys.md)
- System design: [04-architecture.md](04-architecture.md)
- Security, privacy and the privacy wall: [05-security-privacy.md](05-security-privacy.md)
- Payout routes, award states and reconciliation: [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md)
- Pilot design, outcomes and decision rule: [07-pilot-and-analytics.md](07-pilot-and-analytics.md)
- Phases, gates and timeline: [08-delivery-roadmap.md](08-delivery-roadmap.md)

## Open decisions

- **North star and streak definitions:** Proposed; product founder decides before build (§5.4, §6.1).
- **Participation payment, arm A only or all arms:** default arm A only, pending G-S and final registration (§5.3).
- **Research withdrawal and when the participation payment is due:** Proposed default; ethics committee and G-L3 decide; uncertain (§5.3).
- **Margin hold in Phase 3:** Proposed default; founder to confirm (§6.2).
- **Post-pilot sales segment (200–2,000 staff):** Proposed; founders decide after Phase 3 (§2.2).
- **Any HR need to see an enrolment list:** not allowed today; would need G-L3 and the contract (§3).
- **Unverified market and regulatory claims** tagged **[assumption — verify]** must be checked before use in a pitch (§1, §3.2).
