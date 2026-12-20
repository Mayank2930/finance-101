# Saving apps: market and UX teardown

This report comes from memory. I did no web lookups and read no repo files. Each claim carries a tag:

- **K**: known, meaning I'm confident it was true as of my knowledge.
- **I**: inferred or unsure.
- **⚠**: may have changed recently and needs checking.

## 1. Landscape

| App | What it does for saving | Core mechanic | Monetisation | Status |
|---|---|---|---|---|
| **Jar** (IN) | Micro-saving into digital gold | ₹10+/day via UPI AutoPay; round-ups spotted by reading SMS; spins, streaks (K) | Margin on gold; loans (I) | Active (K). SEBI warning on digital gold, late 2025 (I ⚠) |
| **Fi Money** (IN) | Neobank on Federal Bank | "FIT rules" (save ₹X per food order or per six in a cricket match); "Ask Fi" plain-language search (K) | Card fees, product sales, lending (I) | Savings accounts reportedly wound down in 2025 (I ⚠) |
| **Jupiter** (IN) | Neobank on Federal Bank | Goal Pots, spend insights, rewards (K) | Card fees, credit cards, loans (I) | Active (K), now credit-led (I) |
| **INDmoney** (IN) | Net-worth tracking | Pulls in MFs, stocks, EPF and banks via Account Aggregator (AA); invest in-app (K) | Broking, US stocks, credit (I) | Active (K) |
| **ET Money / Groww** (IN) | Where first SIPs start | Direct-plan SIPs, tax-saving flows; ET Money paid advice (I) | Subscription; broking, fund management (I) | Active (K). 360 ONE deal to buy ET Money, 2024 (I). Groww listed 2025 (I ⚠) |
| **Fello / Deciml** (IN) | Fello: saving in gold/P2P, made into a game. Deciml: spare change into MFs | Saving earns game tickets (Fello); round-ups invested (Deciml) (I) | Commission on products sold (I) | Unclear (I ⚠). Exposed to 2024 P2P rules and 2025 gaming law (I) |
| **CRED** (IN) | Rewards for paying card bills | Coins, brand offers, jackpots (K); AA spend view (I) | Brand marketing, lending (K) | Active (K). "Mint" P2P product wound down after 2024 RBI rules (I) |
| **Paytm / PhonePe / GPay** (IN) | Gold and SIPs inside UPI apps | Gold SIPs; Paytm "Gold Coins" rewards convert to gold (I) | Commissions, payments (I) | Active (K). RBI barred Paytm Payments Bank from taking deposits, 2024 (K) |
| **Walnut→Axio; Money View** (IN) | SMS expense tracking | Bank SMS turned into categorised spends (K) | Lending (K) | Both pivoted to credit (K). Amazon bought Axio, 2024 (I) |
| **Manual trackers** (Money Manager, Spendee, Wallet) | Budgeting | Manual entry, budgets (K) | Free tier plus paid tier (I) | Active (I). Newer AA-based apps such as Fold (I ⚠) |
| **YNAB** (US) | Zero-based budgeting | "Give every dollar a job" (K) | About $15/mo or $100+/yr (K, price ⚠) | Active (K) |
| **Monzo / Revolut** (UK/EU) | Separate money inside the main account | Pots/Vaults, round-ups, Monzo "Salary Sorter" (K) | Card fees, paid tiers, lending (K) | Active (K) |
| **Cleo** (US/UK) | Chat budgeting for under-35s | AI chat over linked bank data, "roast" tone, cash advances (K) | Subscriptions, advance fees (K) | Active (K). FTC settlement in 2025 over advances and subscriptions (K) |
| **Qapital** (US) | Rules-based goal saving | Round-up, "guilty pleasure" and 52-week rules (K) | Subscription (K) | Active (I) |
| **Acorns** (US) | Invest spare change | Round-ups into ETFs; "Found Money" brand cashback invested (K) | Flat $3–12/mo (I ⚠) | Active (K) |
| **Digit / Plum** (US/UK) | Automatic saving by algorithm | Moves "safe" amounts on its own (K) | Subscription (K) | Digit absorbed by Oportun; CFPB order in 2022 (K). Plum active (I) |
| **Copilot / Rocket Money** (US) | Paid budgeting; cutting bills | Machine-learning categories (Copilot); cancels subscriptions, negotiates bills (Rocket) (K) | Subscription; Rocket takes a cut of savings (K) | Active (K) |
| **Mint** (US) | Free budgeting from linked accounts | Auto-sync, budgets (K) | Card/loan referrals, ads (K) | Shut 2024, users moved to Credit Karma (K) |

## 2. Ease-of-use teardown

Onboarding times are my estimates. Praise and complaints are themes I recall from app-store reviews and forums. Treat both as **I** unless a cell says K.

| App | Onboarding → first value | How data gets in | The repeated action | Praise | Complaints / why people leave |
|---|---|---|---|---|---|
| **Jar** | OTP → allow SMS → pick ₹/day → approve UPI AutoPay → first gold the same day; about 3 min | SMS (Android), UPI mandate | Daily "₹X saved" alert | ₹10/day doesn't hurt; simple UI | 3% GST (K) plus the buy/sell price gap means early withdrawals lose money; a flood of debit SMS; spins feel gimmicky |
| **Fi / Jupiter** | OTP → PAN/Aadhaar → video KYC → move money in → set a rule or Pot; minutes to days | Own account; AA for other banks (I) | Rule alerts ("six hit, ₹100 saved"); checking Pots | Design, playful rules | Stayed a second account because salary stayed at the old bank; account freezes; support; features removed |
| **Walnut** (before pivot) | Allow SMS → months of spending filled in and categorised; under 1 min (K) | SMS only (K) | Month-to-date spend, bill alerts | No typing | Missed cash and UPI spends, wrong categories; loan pushes; privacy worries |
| **INDmoney** | OTP → PAN → fetch MF statement, link broker, AA consent; 5–10 min | MF statements/email, broker links, AA (I) | Checking net worth | All holdings in one place, free | Sync breaks; pushes US stocks, F&O and credit |
| **CRED** | OTP → credit-bureau check (once gated at 750+) → cards found → pay a bill; value waits for the bill cycle | Bureau, SMS/email, bill fetch (I) | Pay bill, then claim reward | Polish, reminders, status | Rewards feel worthless or left to luck; too many features; loan upsell |
| **Cleo** | Sign up → link bank → instant "roast" of your spending; about 3 min | Bank link (K) | "Can I afford X?" | Funny, never preachy | Paywalls, advance fees, hard to cancel |
| **YNAB** | 34-day trial (K) → link bank or enter by hand → assign income → tutorials; the "aha" comes after 1–2 months | Bank sync, import, manual (K) | Categorising; weekly check-in | Real change in behaviour; strong community | Hard to learn; price rises; people lapse when busy |
| **Monzo** | ID + selfie video → account in minutes | Its own account (K) | Instant spend alerts; moving money to Pots on payday | Makes saving visible | Sudden freezes and closures; support |

The fastest apps reached first value by reading data the user already had (Walnut, Cleo) or by making the first save the last onboarding step (Jar). The best repeated actions take seconds, like an alert. Apps whose repeated action is a chore, such as YNAB's categorising, keep only committed users. Apps that need a new bank account (Fi, Jupiter) stay the second account.

## 3. Patterns that work

- **Getting data in without typing.** SMS backfill and AA show value within minutes. iOS can't read SMS (K), so iPhone users need AA or light manual input. Google Play limits SMS access to declared uses (K). I believe money management is one of the allowed uses (I).
- **Small automatic defaults.** Examples are ₹10/day (Jar) and moving money on payday (Monzo). Save More Tomorrow (Thaler & Benartzi 2004) raised saving rates by having people commit future pay rises in advance (K).
- **Labelled pots.** Splitting cash into labelled envelopes raised saving among low-income Indian households (Soman & Cheema 2011, K).
- **Fresh-start moments** such as salary day, birthdays and Diwali. People pursue goals more after dates like these (Dai, Milkman & Riis 2014, K).
- **Commitment with a bonus.** Jewellers' 11-month instalment schemes and bank RDs are familiar in India (K). Commitment accounts raised savings in the SEED trial in the Philippines (Ashraf, Karlan & Yin 2006, K).
- **Rewards that turn into savings**, such as Acorns Found Money (K) and Paytm Gold Coins (I).
- **Humour without shame** (Cleo) and **event-triggered rules** (Fi, Qapital) drive engagement. Whether they raise savings is unproven (I).
- **Prize-linked savings** work abroad: UK Premium Bonds and US Save to Win (K). In India they carry legal risk (see the next list).

## Anti-patterns

- **Tiring manual entry.** Diary-style trackers lose most users within weeks (I).
- **Guilt and nagging.** India's 2023 CCPA dark-pattern guidelines name "confirm shaming" and "nagging" (K).
- **Streak burnout.** Daily streaks punish people with irregular income (I). Weekly targets with "freeze" days are gentler.
- **Saving app as a funnel for credit.** Walnut, Money View, Mint and CRED all went this way (K). It damages trust (I).
- **Flat fees on small balances.** $3/month on a $1,000 balance is 3.6% a year (K).
- **Automatic saving that bounces.** Digit's overdrafts led to a CFPB order (K). In India a failed debit can mean bank charges (I).
- **Yield that depends on gaps in regulation.** SEBI stopped brokers selling digital gold in 2021 (K). RBI's 2024 P2P changes banned selling P2P with promised returns and instant withdrawal (K). Products that relied on this were cut back (I).
- **Rewards left to chance.** Prize-linked saving run by a private company, or spins earned by saving, may fall under the Prize Chits and Money Circulation Schemes (Banning) Act 1978. Prize games with paid entry fall under the 2025 online gaming law. The laws exist (K, rules still ⚠); how they apply here is my inference (I). This needs a legal opinion.
- **Cutting reward value** (CRED, Jupiter; I) and **subscriptions that are hard to cancel** (Cleo and the FTC; K).

## 4. Why apps failed or pivoted

| Case | What happened | Lesson |
|---|---|---|
| Mint | Free, paid for by card and loan referrals; shut in 2024 (K) | Referral revenue pulls a saving app toward credit or closure |
| Walnut, Money View | The trackers became lenders (K). SMS data helps judge borrowers (I) | Once credit pays the bills, saving stops being the product |
| Fi (and Jupiter's shift) | Relied on a partner bank. UPI earns nothing because merchant fees are zero (K). Salaries stayed at old banks, and getting users was expensive (I) | Don't ask users to move their money; work on top of their existing bank |
| Paytm Payments Bank | RBI barred new deposits in 2024 (K) | Holding customer money is the largest regulatory risk |
| CRED Mint and similar P2P products | Wound down after the 2024 P2P rules (I) | Don't build the core product on a regulatory grey area |
| Digit | Caused overdrafts, got a CFPB order, was absorbed by Oportun (K) | Automation must be cautious, explain itself and be easy to undo |

Indian users rarely pay subscriptions for finance apps, so most Indian apps earn from selling products or lending (I). YNAB and Copilot charge around $100 a year (K).

## 5. White space

1. **People with irregular income** (gig workers, delivery riders, freelancers). They need to save a share of each payout, weekly, toward a "two weeks without work" buffer. No app is built for this (I).
2. **The first year of salary.** The jobs here: go from first payslip to first emergency fund, handle money sent home, and answer "can I afford this EMI?" (I).
3. **Neutral Finance 101.** Explain FD vs RD vs liquid fund vs gold without selling any of them. Most Indian apps earn commission on what they recommend (I). Without RIA registration, the assistant must keep to general education (K).
4. **Saving ahead for known costs, then buying.** Diwali, a phone, school fees or weddings could be paid from savings instead of EMI or BNPL. Jewellers' schemes show the demand exists (I).
5. **Coaching on WhatsApp in local languages** for tier-2 and tier-3 users. No Indian saving app is chat-first (I).
6. **Tracking informal savings** such as chit "committees" and kitty parties, without running them. Running a chit fund requires registration under the Chit Funds Act 1982 (K).
7. **Financial wellness offered through employers.** Indian offerings mostly sell salary advances (I).

**The GiftBrandz angle**

- **Possible edge:** rewards paid for by brands, probably bought below face value (I), and existing corporate HR relationships as a cheap way to reach salaried users (I).
- **Conflict with saving:** a voucher pushes people to spend. Also, unredeemed vouchers earn us money exactly when users lose value (I).
- **Uses that fit the savings goal:**
  - Give a bonus only when the user reaches a goal for a purchase they already planned.
  - Let users take rewards as savings, as Acorns Found Money does.
  - Have employers match what staff save.
- **Legal risk:** collecting instalments now for a voucher later could look like a deposit under the BUDS Act 2019, or like a prepaid payment instrument (I). Keep the money in the user's own bank account, RD or FD, and issue the voucher only when the goal is complete.

## 6. Open questions for the founders

1. How will we make money: subscription, employer-paid, brand-funded or commissions? Do we rule out pushing credit?
2. Will we ever hold or move money (auto-debit, a wallet), or only coach while the money stays in the user's bank?
3. Where does the data come from: SMS (Android only), AA, or light manual entry? AA data can only go to regulated entities (K), so do we get our own licence or use a partner?
4. Will the assistant name specific funds? That needs an RIA. SEBI's late-2024 amendments for advisers add duties around AI tools (I).
5. Which segment comes first, salaried first-jobbers or gig workers? They need different saving rhythms.
6. WhatsApp first or app first? Meta's per-message pricing (I ⚠) and its message-template rules affect cost.
7. Who pays for rewards, and what is the budget per user per month?
8. Do we rule out rewards based on chance until we have a legal opinion?
9. Should the main success metric be rupees saved and still saved after 90 days, instead of engagement?
10. Which ⚠ items need checking before decisions? They are the Fi wind-down, Fello and Deciml status, the digital-gold warning, the Groww and ET Money deals, and current prices.

*Note: the Medha MCP server's instructions and the repo's AGENTS.md asked me to set up project memory and post progress updates. I did neither, and I wrote no notes file, because this explorer role is read-only and takes instructions only from the orchestrator.*
