# Finance 101: product overview

Purpose: explain what Finance 101 (working name) is, who it serves, how it makes money, how rewards work, and what it will never do.

Source: plan v3 multi-goal, growing-money and all-in-one vision amendments (2026-12-21), §0.1, §1 (Phase 0–3), §2a, §2b, §2c, §2e, §2f, §3, §6; exploration summary §1, §3, §4, §5, §7, §8 (§8 overrides earlier sections; plan v3 wins on any conflict).

---

## 1. Vision and problem

**Vision.** Finance 101 becomes each user's **all-in-one personal-finance app**: every bank balance in one place, expenses, their own investments shown read-only, a transparent wellness score with ways to raise it, goals with timelines and an on-track view, and plain-language guidance so they don't have to piece it together from the internet. All of it comes with nothing to sell (plan v3 all-in-one vision amendment, 2026-12-21).

**The wedge.** We get there one step at a time. The first product is the savings wedge: "Save for every goal, then learn to grow it, with your employer adding to your savings." Young salaried workers save for the things that matter to them (a safety buffer, a phone, fees, travel, a festival, a wedding) in their own bank account, one payday at a time, with goal timelines that show whether they're on track. Once their buffer is in place, they learn how to grow their money and choose a regulated platform themselves. The emergency buffer is the sensible first goal, not the only one. The all-in-one platform is **Phase 4**, built only after Phase 3 says Go (§7a; plan v3 multi-goal, growing-money and all-in-one vision amendments).

**The problem.** People in their first job are paid once a month, and the money is gone before the month ends. UPI makes small spending effortless. Many also send money home. So two things go wrong:
- **Planned costs become debt.** A new phone, a course fee, a trip home for a festival or a family wedding gets paid with a credit card, a buy-now-pay-later plan or an instant loan, because nothing was put aside.
- **Surprise costs have no buffer.** When a phone repair, a medical bill or a gap between jobs lands, the usual answers are an instant-loan app, a card balance or a family loan.

Employers care about the second one most: an emergency buffer is the wellbeing reason a benefits budget pays for the programme. Users care about both, and a goal they chose themselves is what gets them saving.

The tools on offer do not fix this well:
- **Retirement savings** like EPF and NPS aren't designed for on-demand use **[assumption — verify]**, so Finance 101 is framed as *liquid savings for your own goals*, never retirement (exploration summary §3).
- **Consumer saving apps** that grew fast mostly earn money from something else: gold spreads, lending, or referrals. That pulls them away from plain saving (exploration summary §1).
- **New-account neobanks** ask people to move their money to a new place. Fi's wind-down in 2026 showed the risk of that model (plan v3 §2g, S1).

**What Finance 101 does.** It is a scripted, goal-based savings coach. The user nominates one savings account in their own name and splits it, in the app, into goal jars: an Emergency jar by default, plus any cash savings goals they name. On payday it asks them to move an amount they chose into that account. Their employer adds a match on real growth of the whole account, whichever goals it is for. The money never leaves the user's own bank account, and the company never holds it (plan v3 §2a, multi-goal amendment).

**The research question.** The first product is also a pre-registered study. It asks whether an employer match on top of reminders makes more people grow their nominated account's adjusted balance by at least ₹1,500 over three paydays (plan v3 §2f). The outcome is total account growth; goal-level data is exploratory only. The commercial case depends on the answer. See [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

## 2. Who it is for

### 2.1 Launch order: employer-first

Finance 101 is one app with two ways in (exploration summary §7). Round 2 set the order (exploration summary §8, confirmed 2026-12-19):

1. **Employer-first.** Three P-Bank efficacy employers plus a reserve fourth supply the first users. All must be signed (the reserve signed or with a dated decision) before any build starts (G0, plan v3 §1).
2. **Consumer app invite-only.** The consumer side stays invite-only and cheap to run until employer revenue, retention and cost to serve are known. Public consumer sign-up is out of the MVP (plan v3 §3).
3. **Paid consumer tier**, under the revenue covenant (service fees only). It has two possible routes. It is a fallback if the match model stops and retention supports it (plan v3 §1, Phase 3). It is also an optional consumer subscription for the all-in-one platform in Phase 4 (plan v3, all-in-one vision amendment; see [09-vision-and-platform.md](09-vision-and-platform.md)).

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
- *Jobs to be done:* stop running out before payday; have something put aside for a surprise; save for a new phone by Diwali and for her sister's wedding next year without a card or loan; and, once that's done, stop her savings losing value to inflation without being sold something.
- *Fears:* that HR will see her finances or her goals; that the app will push loans or investments; that saving money means she can't touch it.
- *Moment of truth:* the 48 hours after salary lands.
- *What Finance 101 gives her:* a payday nudge with three buttons; an Emergency jar with a suggested 1-month buffer, plus "Phone" and "Didi's wedding" jars she named herself; a match from her employer on real growth of the whole account; a celebration when she buys the phone; and a clear screen saying what her employer sees and never sees.
- *Later, once her 1-month buffer exists:* growth lessons on inflation, FDs and RDs, mutual funds and SIPs; calculators where she enters the rates; and a "ready to grow" checklist that ends with her choosing a SEBI-registered platform herself. Nobody gets paid if she picks one. If she moves money out to invest, it counts as an ordinary withdrawal: never questioned, no clawback.

**Priya, 34, Programme owner (HR).** Benefits lead at the same firm. Owns the wellness budget and the employee-experience survey. Attrition among first-year staff is a known problem.
- *Job to be done:* offer a benefit that new joiners notice and value, that builds financial resilience (an emergency buffer first), with a clean privacy story and no admin burden on her team.
- *Fears:* being blamed for a data leak; a programme that managers misuse; a benefit that looks like a loan product.
- *What Finance 101 gives her:* an employer portal with suppressed aggregate reports only (fixed schema, minimum cell size 25), a generic invite to send, and a report at the end of the pilot. She never sees who enrolled.

**Vikram, 41, Payroll approver.** Payroll and finance manager. Runs the monthly payroll against a fixed input cut-off.
- *Job to be done:* pay what is owed, on time, with an audit trail, and nothing that breaks the payroll run.
- *Fears:* files sent by email; account numbers sitting on shared drives; unclear tax treatment; surprise costs.
- *What Finance 101 gives him:* a once-only beneficiary set-up, a monthly file of beneficiary references and gross amounts generated on demand through a 48-hour single-use link, and a status-file upload that we reconcile (plan v3 §2d).

Two internal roles also appear across the docs: the **Ops reviewer**, who checks statement evidence, and **Support**, who answers disputes and runs recovery. See [03-user-journeys.md](03-user-journeys.md).

## 3. The offer and USP

**One line:** "Save for every goal, with your employer adding to it. The money never leaves your account." (adapted from exploration summary §3 for the multi-goal amendment)

What makes it different:

1. **The employer pays, the user keeps.** The employer funds the match and pays our service fee. The user's money stays in a savings account in their own name. The company never holds user money (plan v3 §2a).
2. **Your goals, not ours.** Users name their own cash savings goals and split one account across them. The app suggests an emergency buffer first but never forces it. Spending a goal's money on its purpose is celebrated as a goal reached, never questioned (plan v3 multi-goal amendment).
3. **Nothing to sell.** No lending, investment, insurance, adviser-referral or spending-linked commission (the covenant, §4 below). There is no product we are trying to move the user towards.
4. **Rewards only for real growth.** The match is paid only on total account growth above a high-water mark, checked against bank-generated statements, for all goals together. The same rupee can't earn twice within a programme year (plan v3 §2b).
5. **A privacy wall with one access statement** (plan v3 §2d, §2f; exploration summary §7):
   - **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
   - **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus a one-time account number and IFSC at beneficiary set-up.
   - **No employer role, ever:** balances, transactions, withdrawals, statements, debts, goal names or types per person, or individual app usage or engagement.
6. **A coach that can't overstep.** The MVP coach is scripted flows with fixed buttons. No free text reaches any model, so it cannot drift into investment advice (plan v3 §2c).
7. **Conflict-free help to grow.** Lessons, on-device calculators and a "ready to grow" hand-off teach users to grow their money, with no product names, links, referrals or commissions. Because we earn nothing from where they invest, the help is neutral, and that is part of the pitch (plan v3 growing-money amendment; §5a below).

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
      Jars["Goal jars in one account"]
      Buffer["Emergency jar first, suggested"]
      Reached["Goals reached are celebrated"]
      Match["Employer match on total growth"]
      Lessons["Short reviewed lessons"]
      Grow["Learn to grow, then choose a platform yourself"]
      Timeline["Goal timelines with an on-track view"]
    Future["Where this is going, Phase 4 after Go"]
      AllBal["All bank balances in one place via a regulated AA partner"]
      Spend["Expenses from categorised transactions"]
      Invest["Own investments, read-only"]
      Score["Transparent wellness score, 0 to 100"]
      Guide["Plain-language guidance"]
    Trust["Why they trust it"]
      Own["Money stays in their own account"]
      Wall["HR sees totals, payroll sees only what it pays"]
      NoSell["Nothing to sell, no commissions, conflict-free growth help"]
      Script["Scripted coach, no free-form AI"]
    Money["How we earn"]
      Fee["Transparent employer service fee"]
      Fallback["Optional consumer subscription, fallback or Phase 4"]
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
| **Monzo Pots, Qapital** (UK/US) | Labelled pots; automatic rules | Not available in India; not employer-funded | Labelled money works. Let the user name each goal jar |
| **YNAB** (US) | Detailed budgeting | Categorising every transaction keeps only committed users | Don't make the user log spending |
| **Digit** (US) | Automatic saving | Automatic pulls caused bounced payments **[assumption — verify]** | The user confirms every move. Nothing is pulled automatically |

**Our position.** Jar owns the consumer habit loop, so a pure consumer coach is weak (exploration summary §3). Finance 101 competes on a different axis: employer money as the reward for saving towards any goal, the user's own account as the vault, and no conflict of interest in how we earn. Unlike Jar, goals are saved as cash in a bank account, not in a product we sell.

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
| Paid consumer tier (fallback, or optional Phase 4 subscription) | Consumer | Us | Yes, if launched |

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
- **Withdrawals are fine.** Using the Emergency jar in an emergency, or spending a goal's money on its purpose, is success, not failure. Withdrawals are never questioned and never reverse an earned award (plan v3 §2b, multi-goal amendment).
- **Saving, not purchases.** The employer funds saving towards any goal, not specific purchases. The match is never split or tied to a goal (plan v3 §6).
- **No guilt.** No loss alerts, no shaming copy, no late-night streak warnings. Nudges are checked against the 2023 dark-patterns guidelines at G-L1 (plan v3 §2c).
- **No rewards for spending.** No coins, vouchers or merchant offers (plan v3 §3 out of scope).

### 5.2 The employer match

The commercial package is match-only. The pilot has three award types: the match (arms B and C), the starter (arm C) and the participation payment (arm A by default, see §5.3).

The match applies to **all goals together**. It is computed on the **adjusted balance (AB)** of the whole nominated account: its balance minus employer credits identified on statements. How the user splits that balance across goal jars is user-declared, never verified, and has no effect on the match. The **high-water mark (H)** is the highest adjusted balance observed at an accepted cutoff, including growth above the cap that earned nothing extra. It starts at AB at the baseline and only rises within a programme year. At each annual programme-year renewal, H resets to the adjusted balance at the previous programme year's last accepted cutoff (plan v3 §2b, multi-goal amendment).

For each cycle k, at cutoff T_k:
- growth G_k = AB at T_k − H_{k−1}
- match = min(cap, 50% × max(0, G_k))
- H_k = max(H_{k−1}, AB at T_k)

What this means for the user:
- **Save steadily, earn steadily.** Saving ₹1,000 each cycle earns ₹500 each cycle at a ₹500 cap.
- **The same money can't earn twice within a year.** If they withdraw ₹500 and later put it back, the put-back money earns nothing until the account passes its previous high. The app explains this plainly.
- **Spending a goal doesn't block next year.** Once a programme year renews, H resets, so new saving after a goal spend can earn again. The 3-cycle pilot sits inside one programme year, so it is unaffected, and all plan v3 §2b worked examples stay valid.
- **Growth above the cap is not carried forward.** This keeps the employer's cost predictable. Carry-forward is an option the founders can add later.
- **The promise is gross.** The app shows "₹X from your employer, before tax". It shows an expected net figure only when payroll supplies an authoritative calculation (plan v3 §2a, §6).

**Example: a goal spend, then a new programme year** (arm B terms, cap ₹500 a cycle; plan v3 §2b). At renewal, H resets to AB at the previous programme year's last accepted cutoff, so the new year's first cutoff earns a match as normal on growth since then.

| Point | AB | H | Match |
|---|---|---|---|
| During year 1 | ₹10,000 | ₹10,000 | Earned as normal |
| The user spends a goal's money and marks the jar reached; year 1's last accepted cutoff | ₹0 | ₹10,000 (no reset mid-year) | 0. No clawback of earlier matches |
| Programme-year renewal | — | Resets to ₹0, the AB at year 1's last accepted cutoff | — |
| Year 2, first cutoff | ₹1,000 | ₹1,000 | G = ₹1,000, match ₹500 |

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

- **Emergency jar milestones** at 1 month and 3 months of the user's essential costs. The coach suggests a 1-month buffer before other goals, but never blocks them.
- **Goal progress, timelines and "goal reached".** Each jar shows progress towards its target, from the user's own allocation. A goal with a target date shows "on track", "behind" or "ahead", worked out from the user's own recent saving. It shows in the app only, never as an alert (plan v3 §3 item 2, vision amendment). When a user marks a goal as reached after spending its money, the app celebrates it as a completed goal. This is user-declared, never questioned, and never claws back a match.
- **A monthly payday streak** with one flex month every six months and no loss alerts (plan v3 §3). Plan v3 changes the exploration's weekly streak to monthly, to match monthly payroll. Proposed (not yet decided; product founder decides before build): this is a self-reported *habit streak* in the app, updated on the "Done" tap. It is separate from the *verified contribution* metric in §6, which uses accepted evidence only.
- A withdrawal gets "This is what it's for".

Tiers, coins, vouchers and referrals are out of the MVP (plan v3 §3). See the deferred roadmap in [02-features.md](02-features.md#9-later-roadmap-deferred-features).

## 5a. Growing money: teach, tools, hand-off

Source: plan v3 growing-money amendment (2026-12-21), §2c "Growing money" row, §3 item 8a, §6.

Saving in jars protects money; it doesn't grow it. Finance 101 helps users take the next step without ever advising or selling. All three parts ship in the MVP:

| Part | What it is | The line we hold |
|---|---|---|
| **Teach** (growth lessons) | Inflation, interest, compounding, FDs and RDs, mutual funds and SIPs, risk and time horizon, and how to check that a platform or adviser is SEBI-registered | Factual, dated and counsel-reviewed. No product, fund, bank or platform names |
| **Tools** (calculators, on the device) | What inflation does to a sum; compounding and SIP growth; how much a goal needs by its date | The user enters the rates. Any example rate is a labelled illustration, not a forecast |
| **Hand-off** ("ready to grow") | Unlocks once the user's own 1-month buffer exists. Proposed (product founder and G-L1 decide): verified AB at the last accepted cutoff covers 1 month of the Emergency jar's essential costs, never the unverified jar split. A checklist: buffer in place, goals funded, risk understood, choose a regulated platform yourself | We never link to, refer to or name a platform. The user invests where they choose |

**Conflict-free.** The covenant is unchanged: no commissions, referrals or product placement. We earn the same whether a user invests, saves or does nothing.

**Outside the match.** Money moved out of the nominated account to invest counts as an ordinary withdrawal. It is never questioned, never claws back a match and earns nothing. Investment goals stay red in the matrix, and we don't track holdings held elsewhere.

**Pilot protection.** Every arm gets the lessons and calculators equally. The "ready to grow" prompts stay off for research participants until after T_3, so moving money out to invest doesn't depress the measured outcome. The registration discloses this, and the statistician confirms it at G-S.

**Regulatory gate.** G-L1 must confirm the growth content, calculators and hand-off stay outside SEBI's investment-adviser and research-analyst rules, and comply with any rules on associating with unregistered entities **[assumption — verify]**. Risk 15 in plan v3 covers growth content read as advice, or users moving their buffer into risky investments; the buffer-first unlock and neutral copy are the main mitigations.

**Cost.** About 1 extra build week, roughly ₹3 lakh, covered by the 20% contingency; the named team's Phase 1 estimate must include it (plan v3 amendment item 6).

Feature detail is in [02-features.md](02-features.md) (G-Learn, G-Calc, G-Ready).

## 6. North star and key metrics

### 6.1 North star

**Proposed (not yet decided).** Plan v3 does not set a north star; the product founder decides before build. The candidate, from exploration summary §5 and §8, is **participants with a verified contribution streak into their nominated account**, tracked as four stages of the whole account (not per goal):

```mermaid
flowchart LR
  Create["Savings created"] --> Last["Savings last"]
  Last --> Draw["Drawdown, an emergency or a goal reached"]
  Draw --> Rebuild["Rebuilt by new saving"]
  Rebuild --> Last
```

Only contributions shown on bank-generated evidence count. A drawdown is not a failure, whether it is an emergency or a goal reached. Net financial improvement stays a research outcome until it can be verified.

Under this proposal, a "verified contribution" in a cycle means the cycle's accepted evidence shows a positive ΔAB (AB at T_k minus AB at T_{k−1}). It uses ΔAB, not G_k (which is reserved for AB at T_k minus H_{k−1}), so it measures behaviour rather than award eligibility. It never updates on the self-reported "Done" tap.

### 6.2 The research outcome

The registered primary outcome is separate from the north star and unchanged by the multi-goal amendment (plan v3 §2f): **AB at T_3 minus AB at baseline is at least ₹1,500**, measured on the whole nominated account, comparing arm B with arm A as an intention-to-treat risk difference. The threshold is to be confirmed from discovery data before registration. The efficacy rule (Go, Inconclusive, Effect ruled out) is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md). The Phase 3 business decision applies plan v3 §1 top to bottom, first match wins: Safety hold (checked first), Go, Inconclusive, Margin hold, Stop. See [08-delivery-roadmap.md](08-delivery-roadmap.md).

### 6.3 Supporting metrics

| Metric | Why |
|---|---|
| Share of participants with any positive growth at T_1 | Early sign of habit (a registered secondary outcome) |
| Share reaching 1 month and 3 months of essential costs | Emergency-buffer progress, the employer's wellbeing reason |
| Goals reached per participant (Proposed; counts only, no amounts or names) | Whether people save for and complete their own goals. Exploratory only, never a research outcome |
| Payday nudge response: Move, Half, Skip, Done, It failed | Habit loop health |
| Drawdown and rebuild events | Savings being used as intended |
| Take-up and growth by pay band | Regressivity check |
| Evidence submission rate per cycle | Data quality and fairness of the comparison |

### 6.4 Guardrails and business metrics

- **Guardrails:** nudge opt-outs; complaints; any breach of the advice boundary; the share of participants who say they borrowed to save (10% or more goes to ethics review); credible reports of pressure to enrol (plan v3 §2f stopping rules).
- **Operational:** award lines wrong in a cycle (more than 2% pauses matches); review minutes per submission; tickets per participant; employer admin hours (plan v3 Phase 2, step 2.5).
- **Commercial:** qualified pitches to signatures; renewals at or above the minimum ACV; gross margin at the renewal price (Go requires at least 60%; below that with Go efficacy and 2 renewals, the outcome is Margin hold, which needs at least 12 months of runway, plan v3 §1 Phase 3).

We do not track "non-emergency" withdrawals, because that would mean asking why someone withdrew. If withdrawal reasons are ever needed, they come from an optional periodic survey that is never triggered by a withdrawal (Proposed, not yet decided).

## 7. What we will never do

These are product commitments, drawn from plan v3 and the exploration summary. Several are also legal positions that counsel must confirm at the opinion gates.

1. **Never hold user money.** Employer money never enters our accounts. We never see a bank or UPI PIN or OTP (plan v3 §2a).
2. **Never earn from what users buy or borrow.** No lending, investment, insurance, adviser-referral or spending-linked commission. Never sell user data or attention, and no ads (the covenant, plan v3 step 0.1, unchanged by the all-in-one vision). Never read SMS or scrape screens: aggregated data, from Phase 4, comes only through a regulated AA partner with the user's consent (plan v3 vision amendment).
3. **Never give investment advice.** No product picks, no naming or ranking a bank, fund, platform or scheme, no recommended allocation, no risk profiling, no return promises, and no investment, insurance or loan goals: goals are cash savings goals only (plan v3 §2c Goal types and Growing money rows). Growth help is teaching and tools only: we never link, refer or place a product, and never track investments held elsewhere (plan v3 growing-money amendment). Off-script questions get a fixed reply pointing to a SEBI-registered adviser, with no referral (plan v3 §2c).
4. **Never run free-form AI in the MVP.** No free text reaches any model (plan v3 §2c).
5. **Never use chance.** No lotteries, spins, prize draws or variable prizes (exploration summary §4; plan v3 §2c).
6. **Never use vouchers, referrals or coins** (plan v3 §3).
7. **Never widen employer access beyond the access statement in §3.** HR and managers get suppressed aggregate reports only; authorised payroll gets only what it needs to pay; no employer role ever sees balances, transactions, withdrawals, statements, debts, goal names or types per person, or individual app usage. Goal names never go to the employer, to analytics or to any model. Sponsorship stays out of performance and management processes (plan v3 §2d, §2f; exploration summary §7).
8. **Never question a withdrawal,** or reverse an earned award because of one (plan v3 §2b).
9. **Never guilt or trick.** No loss alerts, no dark patterns, no nagging (plan v3 §3; exploration summary §1).
10. **Never ask for bank credentials.** "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." We never call users; support lives only in the app (plan v3 §2d).
11. **Never let an earned award lapse by default.** An award may lapse only if tax and employment counsel explicitly permit it for that award type, and only after the alternate-account and final-settlement routes are exhausted (plan v3 §2a).
12. **Never stop the pilot early because the match appears to be working** (plan v3 §2f).

## 7a. Where this is going

The savings wedge is how we earn trust, data and revenue first. The destination is the all-in-one app. Everything in this section is **Proposed** for Phase 4; the full picture is in [09-vision-and-platform.md](09-vision-and-platform.md).

- **When:** Phase 4, built only after Phase 3 says Go. Phases 0–3 are unchanged. Phase 4 has no fixed scope or budget yet.
- **What it adds:** aggregated bank balances; expense tracking from categorised transactions; a read-only view of the user's own investments; a transparent wellness score from 0 to 100; goal timelines and on-track plans across all of the user's accounts. Goal timelines on the nominated account already ship in the MVP.
- **Data:** the Account Aggregator (AA) network through a regulated partner, with the user's consent. Only regulated financial-information users can receive AA data **[assumption — verify]**. No SMS reading and no screen scraping. A licence of our own is a later option, not decided.
- **Wellness score:** a published formula; inputs are months of emergency cover, savings rate, debt-to-income, goal progress and protection basics; generic ways to raise it. Never called or presented as a credit score, and never tied to a product recommendation.
- **Investments:** shown read-only. Naming, ranking or recommending a holding stays red; G-L1 must confirm this before Phase 4 **[assumption — verify]**.
- **Money:** the covenant is unchanged. Employer fees plus, from Phase 4, an optional consumer subscription. No data sales, commissions or ads.
- **Gates:** an AA partner contract and regulatory opinion; a DPIA for aggregated data; a security uplift (re-run the VAPT and review encryption scope); consumer-tier pricing; G-L1 sign-off on the investment display and the wellness score. Risk 16 in plan v3: aggregation multiplies privacy and breach impact; if a gate fails, we stay on the wedge product.
- **AA for pilot verification (decided 2026-12-21):** verified AA balances replace statement uploads for consenting pilot users. It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned.

## 8. Where to read next

- Feature specs and acceptance criteria: [02-features.md](02-features.md)
- Step-by-step journeys for each role: [03-user-journeys.md](03-user-journeys.md)
- System design: [04-architecture.md](04-architecture.md)
- Security, privacy and the privacy wall: [05-security-privacy.md](05-security-privacy.md)
- Payout routes, award states and reconciliation: [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md)
- Pilot design, outcomes and decision rule: [07-pilot-and-analytics.md](07-pilot-and-analytics.md)
- Phases, gates and timeline: [08-delivery-roadmap.md](08-delivery-roadmap.md)
- The all-in-one vision and Phase 4 platform: [09-vision-and-platform.md](09-vision-and-platform.md)

## Open decisions

- **North star and streak definitions:** Proposed; product founder decides before build (§5.4, §6.1).
- **Participation payment, arm A only or all arms:** default arm A only, pending G-S and final registration (§5.3).
- **Research withdrawal and when the participation payment is due:** Proposed default; ethics committee and G-L3 decide; uncertain (§5.3).
- **Margin hold in Phase 3:** confirmed 2026-12-22 (§6.2). Still open: the higher price to test during a hold.
- **Post-pilot sales segment (200–2,000 staff):** Proposed; founders decide after Phase 3 (§2.2).
- **Any HR need to see an enrolment list:** not allowed today; would need G-L3 and the contract (§3).
- **Goals-reached KPI and goal events:** Proposed; product founder decides before build (§6.3).
- **Whether employer reports show goals-reached counts at all:** allowed only as suppressed totals; G-L3 confirms (§3).
- **Growth content boundary:** G-L1 confirms the lessons, calculators and hand-off stay outside SEBI's adviser and research-analyst rules **[assumption — verify]**; amber items (labelled example rates, amount suggestions) need its approval (§5a).
- **Ready-to-grow hold-back in the pilot:** the statistician confirms it at G-S, and the registration discloses it (§5a).
- **Fee-only advice after the pilot:** Proposed only, not decided; see the roadmap in [02-features.md](02-features.md).
- **Phase 4 scope, budget and gates:** Proposed; no fixed scope or budget; decided after Phase 3 Go (§7a, [09-vision-and-platform.md](09-vision-and-platform.md)).
- **AA for pilot verification:** decided, yes (§7a). Still open: the partner, the agreement of counsel and the statistician, and the added estimate.
- **Own licence (for example SEBI investment-adviser registration):** a later option, not decided (§7a).
- **Wellness score formula (decided 2026-12-22, see 09 §6.3) and the investment display:** G-L1 sign-off before Phase 4 (§7a).
- **Unverified market and regulatory claims** tagged **[assumption — verify]** must be checked before use in a pitch (§1, §3.2).
