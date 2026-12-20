# Personal Finance 101 savings assistant: product exploration (India-first)

**Tags:** **[K]** known as of my training data · **[I]** inferred or unsure · **[Δ]** may have changed recently, so verify. Untagged text is a design proposal. I used no web access, so all of this comes from memory.

## 1. Personas

| Persona | Savings job | Blocker | Moment of truth |
|---|---|---|---|
| **Riya, 23, first salary** (₹35k take-home, sends ₹8k home) | Stop hitting zero by the 25th and build a first emergency fund | UPI makes small spends effortless; lifestyle creep; family obligations | The 48 hours after salary credit |
| **Arjun, 27, delivery rider** (₹18–30k/month, weekly payouts, bike EMI) | A buffer for bad weeks and repairs, so he doesn't turn to instant-loan apps | Irregular income breaks fixed SIP/RD amounts; distrusts locked money; prefers Hindi voice | Payout day; a week lost to rain |
| **Neha & Karan, 31, young family** (Tier-2 city, one child) | Pay for big yearly costs: April school fees, Diwali, insurance premiums, medical bills | These yearly costs wreck the monthly budget; joint money decisions are unclear | Fee notice, festival season, a hospital bill |
| **Sameer, 29, in debt** (credit card balance, BNPL, instant loans) | Clear high-cost debt, then save | Shame, avoidance, the minimum-due trap (cards charge ~36–45%/yr [I]) | Statement date; a collections call |

"Save more" has to count **high-cost debt principal repaid** as saving. Otherwise the product pushes Sameer to save while his debt grows faster. Gig work is growing fast: NITI Aayog estimated 7.7M gig workers in 2020–21 and projected 23.5M by 2029–30 [K].

## 2. Feature catalogue

Value and regulatory risk are rated High/Medium/Low (H/M/L). Effort: S is up to 2 weeks, M is 2–6 weeks, L is over 6 weeks or blocked on a partner.

| Group | Feature | Value | Effort | Dependency | Reg. risk |
|---|---|---|---|---|---|
| Data in | Chat quick-log ("chai 40"), bank statement PDF upload | M | S/M | none | L |
| | Android SMS parsing (salary, payouts, debits) | H | M | Google Play SMS-permission exception for money-management apps [I] | M |
| | Account Aggregator (AA) link | H | L | Data recipients (FIUs) must be regulated by RBI, SEBI, IRDAI or PFRDA [K], so you need your own licence or a regulated partner | M |
| Understanding | "Where did my salary go" summary, auto-categorisation, daily safe-to-spend amount, gig income smoothing | H | M | data in | L |
| Planning | Labelled goal jars with a photo (tracking only) | H | S | none | L |
| | Emergency-fund, sinking-fund (saving ahead for known costs), debt-cost and payoff planners | H | S | none | L–M (§7) |
| | Goal-based investment allocation | H | L | SEBI RIA (registered investment adviser) | **H** |
| Automation | Payday sweep via UPI AutoPay into a partner RD/FD/liquid fund | H | L | Partner bank or MF distributor as the mandate payee; ≤₹15k per debit without extra authentication [K/Δ] | M |
| | Save More Tomorrow (SMarT): commit now to save part of the next raise | H | S once sweep exists | sweep | L |
| | Save a % of each gig payout; round-ups; "if this, then save" rules | H/M | M | data + sweep | M |
| | Withdrawal friction (24h cooling-off, goal photo) | H | S | partner or vault account | L |
| Education 101 | 2-minute Hinglish lessons and quizzes; explainers at the right moment ("first payslip: what are PF and TDS?") | H | M | content | L if generic |
| | Scam shield (UPI collect-request scams, fake KYC calls, 1930 helpline [K]) | H | S | none | L |
| AI | Q&A, weekly check-in, nudges at key moments, Hindi voice notes | H | M | LLM, speech-to-text, WhatsApp templates | M |
| | Advice-boundary router to a registered adviser | required | M | RIA partner | lowers risk |
| Social | Accountability buddy and "committee" challenges (share progress %, never amounts; **no pooled money**) | M | S/M | none | H if money is pooled (Chit Funds Act 1982 [K]) |
| | Employer team challenges via GiftBrandz corporate programmes | H | M | employer contracts | M (privacy) |

**Ease-of-use patterns worth copying:**
- Monzo's Salary Sorter and Pots, which split pay across goals on one screen [K].
- Jar's one-tap daily UPI AutoPay [K].
- Qapital's and Fi's "FIT" automatic saving rules [K].
- YNAB's "give every rupee a job" [K].
- Cleo's chat-first personality [K].
- Duolingo's streak freeze [K].

Avoid CRED-style rewards paid out as merchant offers that drive spending [I].

**Release cuts**
- **MVP (8–10 weeks, no licences):**
  - Chat coach, in-app, plus WhatsApp if Meta's policy allows (§7).
  - Data in: self-report, statement upload, and SMS parsing if Google Play approves it.
  - Safe-to-spend, goal jars and planners.
  - 101 lessons and the scam shield.
  - Payday nudges with a UPI link that moves money to the user's **own** second "vault" bank account, so the app never holds funds.
  - SMarT pledge reminders.
  - Non-cash rewards, plus small brand-funded vouchers for essentials at milestones.
- **V2 (months 3–6):** AA through a regulated partner; partner RD/FD with an AutoPay sweep; % of each gig payout; automatic savings increases on raises; cash rewards that vest; employer-match pilot.
- **V3 (months 6–12+):** investing through an RIA partner or your own licence; family goals; regional languages; prize-linked savings only in countries where it's legal.

## 3. AI assistant design

**Tone and behaviour.** The coach acts like a calm older sibling who's good with money: warm, brief and never shaming.
- It replies in the user's language (English, Hindi or Hinglish) and uses lakh/crore.
- Each message carries one idea and one action button.
- It explains with everyday comparisons and the user's own numbers, then asks one question to check understanding.
- It prepares transfers, but the user confirms every money movement.
- It only remembers what the user consents to. Asking "Mujhe kya yaad hai?" ("What do you remember about me?") shows the stored details and lets the user delete them.
- A teasing "roast mode" exists only if the user switches it on.

**What it says**
- Payday: "Salary aa gayi: ₹32,400. Plan ke hisaab se ₹4,000 Emergency Fund mein? [Haan] [Sirf ₹2,000] [Is baar nahi]"
- Concept: "Inflation matlab cheezein mehngi hoti jaati hain. Agar daam 5% badhein aur savings account 3% de, toh paisa har saal thoda chhota ho jaata hai."
- Boundary: "Kaunsa fund lena chahiye, yeh SEBI-registered adviser bata sakte hain, main nahi. Par FD, debt fund aur index fund ka farak 2 minute mein samjha sakta hoon. [Samjhao] [Adviser se baat]"

**Proactive vs reactive.** The coach messages first only at key moments:
- payday or a gig payout;
- 3 days before a bill;
- when spending is running ahead of plan;
- when a goal milestone is reached;
- when it spots an instant-loan or scam pattern;
- in the user's appraisal month.

By default it sends at most 3 such messages a week, stays quiet from 10pm to 8am, and sends only a weekly summary when the user is on track. It never nudges anyone to spend and never guilt-trips. Users can ask questions at any time.

**Education, not advice.** SEBI's Investment Adviser Regulations require registration to give investment advice for a fee or other consideration, and the definition includes financial planning. Advice published in widely available media is exempt [K]. A personalised chat reply probably isn't exempt, and a free app that makes money indirectly probably still counts as paid [I]. SEBI's Jan 2025 clarification lets educators use only market prices older than three months [I/Δ]. The coach works in three zones:
- **Green (fine):** concepts, rules of thumb labelled as such, budgeting, bank deposits, debt maths, scams, facts about government schemes, and calculators where the user picks the inputs.
- **Amber (careful):** comparing product types, such as FD vs liquid fund vs index fund, without saying "you should"; showing both tax regimes side by side.
- **Red (refuse and refer to the RIA partner):** named funds, stocks or policies, allocation percentages, when to buy or sell, return predictions.

**Controls**
- A classifier checks each question's intent before the LLM answers.
- Answers come from a reviewed 101 library, with "as of" dates.
- Numbers come from fixed calculators, not the model.
- A sample of conversations is audited.
- The app discloses that the coach is AI.
- No answer is tied to a commission.

Since 2024, SEBI bars regulated firms from working with unregistered people who give advice or claim returns [K], so any MF or broker partner will require these controls. If a user's messages suggest distress, the coach responds with care and offers helplines: Tele-MANAS on 14416 [K] for mental health and 1930 [K] for cyber fraud.

## 4. USP candidates (ranked)

| # | Pitch | Why defensible | For | Requires | vs incumbents |
|---|---|---|---|---|---|
| 1 | **Employer savings match:** "Your company matches what you save." | GiftBrandz already sells to HR and corporate-reward buyers. Matching works: in the H&R Block trial, 0/20/50% matches gave 3/8/14% take-up [K] | Salaried staff, young families | Employer contracts; match paid through payroll, so taxable as salary [I]; employers see only aggregate figures | Jar, CRED and neobanks sell to consumers; benefits firms (Zaggle, Pluxee) focus on meal and expense cards [I] |
| 2 | **Payout autopilot:** "Har payout pe thoda, automatic, kabhi bhi nikaalo." | Deals for payout data with gig platforms. They have duties under the Code on Social Security [K] (in force since Nov 2025 [I/Δ]) and may want worker-welfare tie-ups [I] | Gig workers | Platform deals, partner bank, Hindi voice | Jar's core product saves fixed amounts into digital gold [K/Δ]; this saves a % of actual income into regulated deposits |
| 3 | **Nothing to sell:** "We earn nothing when you spend, borrow or invest." | Incumbents earn from gold spreads, product distribution and loans [I], so copying this would cut their own revenue | Wary first-timers | Revenue that isn't commission | Most free apps make money by selling products [I] |
| 4 | **Debt-to-savings:** "Minimum due se bank balance tak." | Few serve this group, and users who climb out of debt tend to stay | Persona 4 | Credit bureau data through a partner; turning down lender referral fees | Credit-score apps steer users into more credit [I] |
| 5 | **Save now, buy later:** "Hit your phone goal, unlock a brand discount." | GiftBrandz voucher supply and margin | Planned purchases | Brand deals | Rewards waiting rather than spending, but still ends in a purchase |
| 6 | **Hinglish 101 on WhatsApp** | Weak: content is easy to copy, and WhatsApp policy is a risk | Mass market | Content | A channel, not a USP |

**I'd pick #1 to go to market, with #3 as the brand principle.** It puts GiftBrandz's real assets, its corporate buyers and their reward budgets, into users' savings rather than their spending. It also solves the two hardest problems for a savings app: the cost of acquiring users and who pays for rewards. Incumbents don't operate in this space. Later, gig platforms can play the employer role, which brings in #2. The weaknesses are long B2B sales cycles, employees' worry that their employer will see their finances, and no reach to people whose employer hasn't signed up.

## 5. Reward system

**Evidence it builds on [K]**
- **Commitment devices:** a savings account with withdrawal restrictions raised balances ~81% against a control group after a year (Ashraf, Karlan & Yin 2006).
- **Save More Tomorrow:** savings rates rose from 3.5% to 13.6% over 40 months (Thaler & Benartzi 2004).
- **Mental accounting:** Indian labourers saved more when their savings sat in labelled envelopes with photos of their children (Soman & Cheema 2011).
- **Goal-gradient:** people speed up as they near a goal, and starting with some progress already filled in helps (Kivetz et al. 2006).
- **Fresh starts:** dates like a new month, a birthday or New Year prompt new efforts (Dai, Milkman & Riis 2014).
- **Small rewards:** a tiny payment can work worse than no payment (Gneezy & Rustichini 2000).

**Design rules**
- Reward behaviours first (setting up, keeping going), then outcomes (balance kept, months of expenses covered, debt cleared).
- Measure everything relative to income, so low earners can win too.
- Never reward spending.
- **Commitment devices:** opt-in goal locks (24-hour cooling-off now, a partner FD lock in V2) and the SMarT pledge.
- **Mental accounting:** every rupee of reward goes into a named goal.
- **Loss aversion:** used only to protect unvested rewards, never in shaming messages.
- **Goal-gradient:** welcome coins show up as progress already made on the first goal.
- Reduce rewards as automatic saving takes over.

**Currency.** Working name "Gullak coins" (gullak is a piggy bank). 100 coins = ₹10. Cash redemption starts capped at ₹50 per user per month. Coins last 12 months, so there's no rush to spend them.

| Earns | Coins | Vests |
|---|---|---|
| First goal, first auto-save rule, SMarT pledge | 50 each, once | at the first real save |
| A week with a save at or above the user's floor (e.g. 1% of income) | 10 | 30 days |
| Net balance growth held for 90 days | 1 per ₹100, capped | 90 days |
| Emergency fund reaching 1, 3 or 6 months of expenses; each high-cost loan or card cleared | 200–500 | 90 days |
| Lesson + quiz | 5, max 3/day | non-cash only |
| Referral | 100 | after the referred user saves in 8 of 10 weeks |
| Spending, voucher purchases, card swipes | 0 | — |

**Tiers** are based on savings cover and consistency, not balance size:
1. *Shuru* (start): first save.
2. *Pakka* (steady): saved in 8 of 10 weeks.
3. *Surakshit* (secure): 3 months of expenses saved, or high-cost debt cleared.
4. *Azaad* (free): 6 months saved and a savings rate of at least 10%.

Perks include streak shields, a higher interest rate paid for by the partner bank (V2), a session with the RIA partner (V3) and higher match caps.

**Redemption, in default order**
1. **Boost my goal:** coins turn into rupees in a goal.
2. GiftBrandz vouchers for essentials (groceries, fuel, pharmacy, utilities), followed by a prompt to save the cash they free up: "This covers ₹200 you'd spend anyway. Move ₹200 to your goal?"
3. A voucher for the goal's own category, once a purchase goal is reached.

Vouchers for discretionary brands are offered only for a "fun money" goal the user created.

**Streaks.** Streaks are weekly because gig income is irregular. Automatic saves count, so keeping a streak takes no daily effort. Users get two flex weeks a quarter, an idea from Sharif & Shu's research on "emergency reserves" [I]. Missed weeks can be caught up. Comebacks get celebrated, streak bonuses are capped, and there are no late-night "you'll lose your streak" alerts.

**Surprise without chance.** On "surprise days", every user who qualifies gets a bonus. The timing varies, but nobody is picked at random. Users choose their reward instead of spinning a wheel for it.

**Anti-gaming rules**
- Rewards use the month-end minimum balance across **all** linked accounts. That stops users from depositing and withdrawing repeatedly or moving money between their own accounts.
- Withdrawing early forfeits unvested rewards.
- Self-reported data earns only non-cash coins.
- One reward account per KYC-verified person, with checks for many accounts on one device or UPI ID.
- Rewards are counted per week, not per transaction.

**Unit economics.** A non-bank can't earn the interest spread on deposits, and wallet (PPI) balances can't pay interest [K]. A partner bank might fund a higher rate out of its own margin [I]. For example, a user putting ₹2,000 a month into a partner RD, at an assumed 0.5% sourcing fee [I], earns the app ₹120 a year. Spending 30% of that on rewards gives about ₹3 per user per month. So most reward value has to come from:
- the feeling of progress and status;
- **brand-funded** offers, from brands paying to reach new earners plus the GiftBrandz voucher margin;
- **employer-funded** matches.

Track reward cost per rupee of savings still held after 90 days, with a target of 2% or less. Avoid mutual-fund trail commissions as core revenue, because they bring back the conflict of interest that USP #3 removes.

**GiftBrandz, honestly.** Its edge is B2B distribution and brand-funded rewards. The conflict is real: vouchers are spending, their expiry dates push people to spend, and brands want people to spend. Use GiftBrandz to fund and distribute rewards, not as the main thing users redeem.

**Prize-linked savings (PLS) in India: don't.** A private PLS scheme likely breaks several laws [I]:
- the Prize Chits and Money Circulation Schemes (Banning) Act 1978, which bans collecting money for savings schemes and awarding prizes by draw [K];
- the Lotteries (Regulation) Act 1998, which lets only state governments run lotteries [K];
- the Online Gaming Act 2025, which bans games where users deposit money hoping to win, and bars payment systems from processing them [K; rules and start date Δ];
- the BUDS Act 2019 on unregulated deposits, if the app holds user money [K].

Winnings above ₹10,000 also attract 30% tax deducted at source [K; section numbers change under the Income-tax Act 2025, Δ]. A scheme run by a bank might qualify for an exemption, but I know of no Indian bank doing this [I]. I believe Fello gave game tickets for money saved; I don't know whether that survived the 2025 law [I/Δ]. PLS is legal through US banks and credit unions under the American Savings Promotion Act 2014, and in the UK through Premium Bonds [K], so it is an option only outside India. Even prize draws that are free to enter need a legal opinion [I].

## 6. Metrics

**North star: habit savers.** These are users with positive net savings in at least 3 of the last 4 months. Net savings = deposits − withdrawals not spent on the goal + high-cost debt principal repaid.

**Supporting metrics**
1. Median savings rate (net saved ÷ income).
2. Emergency-fund cover: % of users with at least 1 and at least 3 months of expenses saved.
3. Share of users with a recurring save, and how many recurring saves are still running after 90 days.
4. Leakage: % of goal balances withdrawn early for non-emergencies.
5. High-cost debt repaid per user per month.
6. % of lessons followed by a related action within 7 days.

**Guardrail metrics:** nudge opt-outs, reward cost per rupee kept, share of vouchers redeemed at discretionary brands, complaints, and advice-boundary breaches found in audits. Until AA data is available, savings held as cash, gold or in chit funds won't show up, so all of these numbers will undercount.

## 7. Risks and open questions

1. **Advice line:** SEBI's definition of advice includes "financial planning" [K]. Get a legal opinion on the planners before launch. Will you get an RIA licence?
2. **AA access:** will you get your own regulated status or use a partner FIU?
3. **WhatsApp:** Meta's terms reportedly ban general-purpose AI chatbots from the Business API from 15 Jan 2026 [I/Δ], and template messages sent outside the 24-hour window are paid [I/Δ]. Confirm that a finance coach is allowed, and keep the app as a fallback.
4. **Holding money:** a wallet needs RBI prepaid payment instrument (PPI) authorisation, with ₹5 cr net worth rising to ₹15 cr within 3 years [K]. Don't hold user money; use partner banks, where DICGC insures deposits up to ₹5 lakh [K]. Middleware providers can fail: Synapse's 2024 collapse froze Yotta users' funds [K].
5. **Digital gold** is unregulated. SEBI barred brokers from selling it in 2021 [K] and reportedly warned investors again in late 2025 [I/Δ]. Don't make it a default.
6. **DPDP:** the final Rules came out in Nov 2025 with a 12–18-month phase-in [I/Δ]. Restrict the product to users aged 18+ to avoid parental-consent rules and the ban on tracking children [K]. Decide where the LLM runs. Employers must never see individual data.
7. **GiftBrandz catalogue:** does it have enough essential-category brands? Who decides reward categories when brands push for spending?
8. **Shared phones:** many users share phones, so use discreet notifications and an app lock.
9. **For the founders:** consumer-first or employer-first? India only, or global (which changes the PLS answer, the data sources and the regulators)? Which licences will you hold? Who pays for rewards in year 1?

**Status to re-check:** Mint shut down in 2024 [K]; 360 ONE acquired ET Money in 2024 [I]; Fi Money's status in 2025 is unclear [Δ].

**Instructions I didn't follow:** the repo's AGENTS.md and the Medha project-memory MCP server both ask agents to start a Medha session and save memories. I skipped this because the task is read-only and those instructions didn't come from you.
