# 09. Vision and platform

Purpose: describe where Finance 101 (working name) is heading as each user's all-in-one money app, what ships in the MVP, what waits for Phase 4, and the boundaries that hold at every step.

Source: plan v3 all-in-one vision amendment (2026-12-21), §2c, §5, §6; also the multi-goal and growing-money amendments, §2d, §3 and step 0.1. Plan v3 wins on any conflict. Anything plan v3 does not decide is marked **Proposed (not yet decided)**. Outside facts that a gate must confirm are tagged **[assumption — verify]**.

---

## 1. The vision

Finance 101 becomes each user's **all-in-one personal-finance app**. One place, with nothing to sell, where a young salaried person can see and understand their whole financial life:

- **All balances in one place.** Every bank account the user chooses to connect, shown together.
- **Expenses.** Where the money went this month, grouped into plain categories, with optional budgets.
- **Investments, read-only.** The user's own holdings, shown factually. No ranking, no "buy" or "sell".
- **A future stability score.** A transparent wellness score from 0 to 100, with a published formula and generic ways to raise it.
- **Goals with timelines.** Each goal can have a target date and shows "on track", "behind" or "ahead", with the plain arithmetic of how to get back on track.
- **Plain-language guidance.** Short, reviewed lessons and a scripted coach, so users don't have to piece it together from the internet.

### 1.1 Why savings is the wedge

Plan v3 is clear: **savings is the wedge** (vision amendment decision 1). Phases 0–3 are unchanged. We launch employer-first with goal jars, the match and the growth help, and the randomised pilot tests whether it works. The all-in-one platform is **Phase 4**, built only after Phase 3 says Go.

The wedge comes first because:

1. **It earns trust before asking for data.** Users are far more likely to let an app see every account once it has helped them save and never sold them anything.
2. **It has a paying customer from day one:** employers (see [01-product-overview.md](01-product-overview.md) §4). An aggregator with no product sales or ads has no revenue until a subscription works.
3. **It has a measurable outcome:** adjusted-balance growth in the nominated account (plan v3 §2f).
4. **It keeps the regulatory surface small.** The MVP touches no securities data and no AA data.

### 1.2 MVP today versus Phase 4

**In the MVP today:** goal jars in one nominated account verified by statement upload, the employer match above H, goal timelines with an on-track view, lessons and the scripted coach, and the growth lessons, calculators and "ready to grow" hand-off. Revenue is employer fees.

**In Phase 4 (Proposed scope; plan v3 fixes no scope or budget):** balances from every account the user consents to share, expense tracking, a read-only investment view, the wellness score, goals across all accounts, and lesson choice informed by the user's data. Revenue adds an optional consumer subscription.

```mermaid
flowchart LR
  subgraph MVP["MVP: savings wedge (Phases 1-3)"]
    M1["Goal jars in one nominated account"]
    M2["Employer match above H"]
    M3["Goal timelines and on-track view"]
    M4["Lessons and scripted coach"]
    M5["Growth lessons, calculators, ready to grow"]
  end
  subgraph P4["Phase 4: all-in-one platform (Proposed)"]
    A1["Aggregated balances"]
    A2["Expense tracking"]
    A3["Read-only investments"]
    A4["Wellness score 0-100"]
    A5["Goals across all accounts"]
    A6["Personalised lesson choice"]
  end
  AA["Regulated AA partner with user consent"]
  Gate["Phase 3 Go plus Phase 4 gates"]
  MVP --> Gate
  Gate --> P4
  AA --> A1
  AA --> A2
  AA --> A3
  A1 --> A4
  A2 --> A4
  A1 --> A5
  M3 --> A5
  M4 --> A6
```

---

## 2. Capability map

Boundaries come from the plan v3 §2c SEBI coaching matrix: green is allowed, amber needs a G-L1 opinion, red is never done.

| Capability | Phase | Data source | Boundary |
|---|---|---|---|
| Goal jars (cash goals only) | MVP | User input; nominated-account statement | Green for user-named cash goals; red for investment, insurance or loan goals |
| Goal timelines and on-track view | MVP | User's own declared allocations | Green (arithmetic on the user's own inputs) |
| Growth lessons and calculators | MVP | Reviewed content; rates the user enters, on the device | Green; example rates are amber as labelled illustrations |
| Ready-to-grow hand-off | MVP (held back for research participants until after T_3) | User's own buffer status | Green; never names, links or refers to a platform |
| Aggregated bank balances | Phase 4 | AA deposit data **[assumption — verify]** | Green as a display **(Proposed)**; G-L1 and G-L3 to confirm |
| Expense tracking and budgets | Phase 4 | AA transaction data **[assumption — verify]** | Green as a factual display and the user's own budget **(Proposed)** |
| Investment display | Phase 4 | AA holdings data **[assumption — verify]** | Green: read-only own holdings with factual labels. Amber: summaries such as "x% of your investments are in equity". Red: naming, ranking or recommending; buy or sell |
| Wellness score | Phase 4 | AA data plus user-declared inputs | Green: published formula, generic actions. Amber: weighting from the user's own risk data. Red: calling it a credit score; any product tied to it |
| Goals across all accounts | Phase 4 | AA balances plus goal jars | Green **(Proposed)**: same arithmetic, wider input |
| Personalised lesson choice | Phase 4 | Score components | Green **(Proposed)**: choosing a factual lesson, not advising |
| AA for pilot verification | Pilot, if the G-V conditions are met (decided 2026-12-21) | AA balance of the nominated account | Counsel and the statistician must agree by G-V |
| Own licence (for example SEBI investment-adviser registration) | Later option, not decided | — | Not planned |

---

## 3. Account Aggregator approach

### 3.1 Partner model

All Phase 4 data comes through India's Account Aggregator (AA) network, with the user's explicit consent, through a **regulated partner** (vision amendment decision 2). In the AA model as we understand it **[assumption — verify]**:

- a **financial information provider (FIP)**, such as the user's bank, holds the data;
- an **Account Aggregator**, an RBI-licensed entity, carries the user's consent and the encrypted data, and does not read it;
- a **financial information user (FIU)** is the regulated entity that requests and receives the data.

Plan v3 records that only regulated FIUs can receive AA data **[assumption — verify]**. Finance 101 is not a regulated entity today, so the **Proposed** model is that a regulated partner acts as the FIU and makes the data available to Finance 101 under a contract that G-L1 and G-L3 approve. Whether we can receive the data directly, as an agent or technology service provider of the FIU, or only through the FIU's own systems is a question for the regulatory opinion **[assumption — verify]**. We name no partner or AA here; selection is a Phase 4 gate for aggregation, and is needed by G-V for pilot verification (§3.8).

### 3.2 Consent flow

```mermaid
sequenceDiagram
  participant U as User
  participant App as App
  participant BE as Backend
  participant FIU as FIU partner
  participant AA as Account Aggregator
  participant FIP as FIP bank
  U->>App: Taps "Connect your accounts"
  App->>U: Shows what is shared, why, for how long, and who sees it
  U->>App: Agrees to continue
  App->>BE: Request consent for chosen scopes
  BE->>FIU: Raise consent request with purpose, data types, range, expiry
  FIU->>AA: Consent request
  AA->>U: AA consent screen, user picks accounts and approves
  AA->>FIU: Consent approved
  FIU->>AA: Fetch request within consent
  AA->>FIP: Request data for approved accounts
  FIP->>AA: Encrypted financial information
  AA->>FIU: Encrypted financial information
  FIU->>BE: Decrypted data for this user, per contract
  BE->>BE: Minimise, categorise with rules, encrypt at rest
  BE->>App: Balances, categories, holdings summary
  App->>U: Shows the all-in-one view
  U->>App: Revokes consent in Settings
  App->>BE: Revoke
  BE->>FIU: Revoke consent
  FIU->>AA: Revoke
  BE->>BE: Stop fetches and delete fetched data on schedule
```

Approval happens on the AA's own screen **[assumption — verify]**. Finance 101 never sees bank passwords or OTPs (plan v3 §3 item 9).

### 3.3 Consent scopes and expiry

AA consents are understood to state the purpose, the data types, the accounts, the date range, how often data may be fetched, how long the consent lasts and how long the data may be kept **[assumption — verify]**. **Proposed (not yet decided)** defaults:

| Scope | Proposed default |
|---|---|
| Purpose | Personal finance overview for the user (narrowest that fits) |
| Data types | Chosen per capability; the user can grant balances without transactions, or skip investments |
| History range | 12 months of transactions on first fetch |
| Fetch frequency | See §3.5 |
| Consent duration | 12 months, then re-consent in the app |
| Data life | Matches our retention schedule in §10 |

### 3.4 Data types

All of these are **[assumption — verify]** against the AA network's live data types and the partner's coverage:

| Data type | Proposed use | Phase |
|---|---|---|
| Savings and current account deposits (balance, transactions) | Balances, expenses, savings rate, emergency cover | Phase 4 |
| Term and recurring deposits | Balances; counted in emergency cover only if the user marks them as accessible | Phase 4 |
| Mutual fund holdings | Read-only investment view | Phase 4 |
| Equity and demat holdings | Read-only investment view | Phase 4 |
| NPS | Read-only investment view; never counted as emergency cover | Phase 4 |
| Insurance policies | Protection basics (yes/no only) **(Proposed)**; G-L1 to confirm | Phase 4, if available |
| Loans and credit cards | Debt-to-income **(Proposed)**; user-declared until available | Phase 4, if available |

### 3.5 Refresh cadence

**Proposed (not yet decided):** one automatic fetch a day per consent, plus a limited manual refresh, within the frequency the consent allows **[assumption — verify]**. Balances always carry an "as of" time, and no refresh triggers a notification with amounts.

### 3.6 Revocation

The user can revoke any consent from Settings at any time, or from the AA's own app **[assumption — verify]**. On revocation, fetches stop at once. **Proposed:** fetched raw data is deleted within 30 days, matching the plan's account-erasure window (plan v3 §2d), and derived figures (categories, score) are deleted with it. The score falls back to user-declared inputs and says so; if cover, savings or debt is then unknown, no total is shown (§6.3).

### 3.7 What we never do

- **No SMS reading.** Plan v3 rules it out, and it stays out in Phase 4.
- **No screen scraping** and no collection of bank credentials.

### 3.8 AA for pilot verification (decided)

**Decided, yes (founder, 2026-12-21).** Verified AA balances replace statement uploads for consenting pilot users, removing most of the forgery risk (vision amendment decision 7). It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned. This is the one use of AA data before Phase 4: it covers the nominated account's balance only, and no aggregation features come with it. See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) and [05-security-privacy.md](05-security-privacy.md).

---

## 4. Expenses (Phase 4)

**Categorisation.** **Proposed (not yet decided):** a rules-based categoriser using fields such as transaction type, merchant category codes where present and keyword rules on the narration, maintained as a reviewed rule set. Plan v3 forbids free-form AI and says no free text reaches any model (§2c), so no model reads transactions. The user can recategorise any transaction, and that correction stays with their account.

**Categories.** A short, fixed list (for example rent, groceries, food out, travel, bills, EMIs, money sent home, shopping, other) **(Proposed)**. Money sent to family is its own neutral category, never "leakage".

**Budgets are optional.** The user can set a monthly amount for any category. The app shows spent against budget, in the app only. No overspend alerts with amounts, no guilt or loss language, consistent with the copy rules in [02-features.md](02-features.md) §7.

**Privacy.** Transaction data is the most sensitive data the platform would hold: counterparties are third parties, and narrations can reveal health, religion, family and debt. It is **never sent to the employer** in any form, including aggregates **(Proposed)**; it **never enters analytics** (events carry no amounts, merchants or categories); it is **never sent to any model**; and it never appears on the lock screen or in push, SMS or email text.

---

## 5. Investments (Phase 4, read-only)

The investment view is a **read-only display of the user's own holdings** from AA data (vision amendment decision 4).

| We show | We never show |
|---|---|
| Each holding as the source reports it, with factual labels (type, units, value, as-of date) | Any ranking, rating, star or "top" list of funds, stocks or platforms |
| Total value by type, in the user's own data | Buy, sell, switch or rebalance suggestions |
| A link to the relevant factual lesson (for example "What is an SIP?") | Recommended allocations or model portfolios |
| | Links, referrals or names of platforms to act on |

Holding names appear only as the user's own data; the app never compares one holding with another. Summaries such as "x% of your investments are in equity" are **amber** and stay off until G-L1 rules on them.

**Gate.** G-L1 must confirm the investment display before Phase 4 starts **[assumption — verify]**. If it does not, Phase 4 ships without investments.

---

## 6. Wellness score (Phase 4)

### 6.1 What it is

A **transparent wellness score from 0 to 100** that answers "how steady is my money, and what would make it steadier?" Its formula is published in the app and in this document. Its inputs are months of emergency cover, savings rate, debt-to-income, goal progress and protection basics (vision amendment decision 3).

### 6.2 What it is not

- It is **not a credit score**, and is never called or presented as one. It does not predict loan approval and is never shared with a lender.
- It carries **no product recommendations**. No action names a bank, fund, insurer or platform.
- It is **not shared with the employer**, individually or in aggregate **(Proposed)**.

### 6.3 Formula

**Decided by the founder, 2026-12-22; G-L1 must sign off before Phase 4.** The same weights apply to everyone. Weighting by a user's own risk data is amber, so we avoid it.

| Component | Weight | Definition | Full points at | Zero at | Data source |
|---|---|---|---|---|---|
| Emergency cover | 30 | Accessible balances ÷ monthly essential costs, in months; stepped, see below | 6 months | 0 months | AA deposits the user marks accessible; essential costs from the Emergency jar presets |
| Savings rate | 20 | (Inflows − outflows) ÷ inflows, averaged over 3 months | 20% | 0% or less | AA transactions; transfers between the user's own accounts excluded |
| Debt-to-income | 20 | Monthly EMIs and card minimums ÷ monthly take-home | 0% | 40% or more | AA loan and card data if available, else user-declared |
| Goal progress | 20 | Share of dated goals "on track" or "ahead"; goals without a date count as on track if growing | 100% | 0% | Goal jars and timelines (§7) |
| Protection basics | 10 | Three yes/no checks: health cover in place; life cover if anyone depends on the user's income; nominees set on accounts | 3 of 3 | 0 of 3 | User-declared; AA insurance data if available **[assumption — verify]** |

**Emergency cover rewards the first month most.** Points rise in a straight line between these steps:

| Months of cover | 0 | 1 | 3 | 6 or more |
|---|---|---|---|---|
| Points (of 30) | 0 | 15 | 25 | 30 |

Every other component scores linearly between its zero and full points. The total is rounded. Thresholds are illustrative design choices, not financial standards.

**Missing data never raises the score.** Weights are never rescaled.

- **Emergency cover, savings rate and debt-to-income must all be known,** from AA data or declared by the user. Until then the app shows no total and no band, only the parts it knows and what is missing.
- **Goal progress and protection basics** score 0 while they are missing or unanswered. They show as "not yet known", with the points still available.

### 6.4 Score bands (Proposed)

| Score | Band | Plain-language meaning |
|---|---|---|
| 0–39 | Fragile | A surprise cost would probably mean borrowing |
| 40–59 | Building | Some cushion, with clear gaps |
| 60–79 | Steady | Most basics in place |
| 80–100 | Strong | Ready for most surprises and on track for goals |

### 6.5 How to raise it

The ways to raise the score are generic and come from a fixed, counsel-reviewed list:

- **Build cover:** add to your Emergency jar until it covers one month, then three.
- **Raise your savings rate:** save on payday, before spending; try a slightly larger plan amount.
- **Cut high-cost debt:** pay down the costliest debt first; avoid new instant loans.
- **Fund your goals:** check the goals marked "behind"; change the date or the monthly amount.
- **Cover the basics:** check whether you have health cover and nominees set, and learn what each one does.

The actions with the largest points gap come first. None names a product.

```mermaid
flowchart LR
  subgraph Inputs["Inputs"]
    I1["Accessible balances (AA)"]
    I2["Essential costs (Emergency jar presets)"]
    I3["Inflows and outflows (AA)"]
    I4["EMIs and card minimums (AA or declared)"]
    I5["Goal timelines"]
    I6["Protection checks (declared)"]
  end
  subgraph Components["Components and weights"]
    C1["Emergency cover, 30"]
    C2["Savings rate, 20"]
    C3["Debt-to-income, 20"]
    C4["Goal progress, 20"]
    C5["Protection basics, 10"]
  end
  K{"Cover, savings and debt all known?"}
  Score["Wellness score 0-100 and band"]
  NoTotal["No total: show known parts and what is missing"]
  subgraph Actions["Generic ways to raise it"]
    X1["Build cover"]
    X2["Save on payday first"]
    X3["Cut high-cost debt"]
    X4["Fund goals marked behind"]
    X5["Check cover and nominees"]
  end
  I1 --> C1
  I2 --> C1
  I3 --> C2
  I4 --> C3
  I5 --> C4
  I6 --> C5
  C1 --> K
  C2 --> K
  C3 --> K
  C4 --> K
  C5 --> K
  K -->|"Yes"| Score
  K -->|"No"| NoTotal
  Score --> X1
  Score --> X2
  Score --> X3
  Score --> X4
  Score --> X5
```

### 6.6 Recalculation and explainability

**Proposed:** recalculated daily after the AA fetch and whenever a declared input changes, with a weekly trend rather than day-to-day noise. A "How is this worked out?" view shows each component's inputs, its points out of its weight and the formula; the user can correct declared inputs and see the effect at once.

### 6.7 Worked example (illustrative numbers only)

A user takes home ₹40,000 a month. Their essential costs are ₹20,000 a month.

| Component | Inputs | Calculation | Points |
|---|---|---|---|
| Emergency cover | ₹30,000 accessible | 30,000 ÷ 20,000 = 1.5 months; 15 for the first month + 0.5 ÷ 2 × 10 | 17.5 |
| Savings rate | Saves ₹4,000 a month | 4,000 ÷ 40,000 = 10%; 10 ÷ 20 × 20 | 10.0 |
| Debt-to-income | ₹6,000 EMI | 6,000 ÷ 40,000 = 15%; (1 − 15 ÷ 40) × 20 | 12.5 |
| Goal progress | 2 dated goals: one on track, one behind | 50% × 20 | 10.0 |
| Protection basics | Health cover yes, nominees yes, no dependants so life cover counts as met | 3 of 3 × 10 | 10.0 |
| **Total** | | | **60 (Steady)** |

The largest gap is emergency cover (12.5 points left), so the app's first suggestion is "Build cover: add to your Emergency jar until it covers one month, then three." Reaching 3 months (₹60,000) would add 7.5 points, taking the score to 67.5, which rounds to 68.

---

## 7. Goals with timelines

### 7.1 MVP: on-track arithmetic

Goal timelines come forward into the MVP (vision amendment decision 5; plan v3 §3 item 2). Each goal may have a target date. The app shows "on track", "behind" or "ahead", in the app only, never as an alert. This is arithmetic on the user's own inputs, so it is green.

**Proposed (not yet decided; product founder),** consistent with [03-user-journeys.md](03-user-journeys.md) and [04-architecture.md](04-architecture.md) §4.9:

- **Needed per month** = (target − goal's declared allocation) ÷ months left to the target date.
- **Recent saving** = the average declared allocation added to the goal over the last 3 cycles. With fewer than 2 cycles of history, the goal shows "not enough data yet".
- **On track** if recent saving is within 10% of the amount needed (either way); **ahead** if it is more than 10% above; **behind** if it is more than 10% below. The 10% band is Proposed.
- "Behind" is stated neutrally, with two options: change the date, or change the monthly amount. The app shows the amount the user's own arithmetic needs, never a nudge to save more.

Example: a ₹24,000 phone goal, ₹6,000 allocated, 6 months to go. Needed per month is ₹3,000. If the user has added ₹2,000 a month on average, the goal is "behind", and the app shows "₹3,000 a month reaches your date, or move the date to about 9 months from now at your current pace".

### 7.2 Phase 4: across all accounts

**Proposed:** with consented AA data, a goal can draw on more than the nominated account.

- The user can link a goal to balances in other connected accounts, so "allocated" reflects money they actually hold for it.
- "Recent saving" can use observed net saving across the accounts the user chooses, not only declared allocations.
- The match is unaffected: it is paid only on total growth of the nominated account above H (multi-goal amendment decision 2). Linked balances elsewhere never earn a match.

---

## 8. Guidance and learning

The MVP already has 8–12 reviewed 2-minute lessons in English and Hinglish, the growth lessons and calculators, and a scripted coach with fixed buttons, at most 3 nudges a week (plan v3 §3 items 8–8b). Off-script questions get the fixed §2c reply that we don't advise on investments, loans or insurance.

In Phase 4 the platform data changes only **which lesson is surfaced**, never what it says. **Proposed:** a fixed mapping from score components to lessons. Low emergency cover surfaces "Why a buffer comes first". A high debt-to-income ratio surfaces "How interest on loans and cards adds up". Choosing which factual lesson to show is green. Telling a user what to buy, or how much to invest from their own data, is amber or red and stays out. The coach remains scripted, with no free-form AI and no free text sent to any model.

---

## 9. Business model

The covenant is unchanged (vision amendment decision 6). Plan v3 step 0.1 requires a board policy adopting it word for word:

> "Revenue comes only from transparent employer or consumer service fees. We never sell user data or attention, and take no lending, investment, insurance, adviser-referral or spending-linked commission."

The platform is paid for by:

- **employer fees**, as for the wedge (see [01-product-overview.md](01-product-overview.md) §4);
- **from Phase 4, an optional consumer subscription** (the paid tier from ES §8). Pricing is a Phase 4 gate. **Proposed:** the savings wedge stays free for sponsored users, and the subscription covers the aggregated features for anyone, sponsored or not.

There are **no ads, no data sales and no commissions**. Aggregated data never targets offers, because there are none.

---

## 10. Privacy and security uplift for Phase 4

Aggregation multiplies the impact of any breach (plan v3 risk 16). Phase 4 needs a security uplift before any AA data arrives. The controls below extend [05-security-privacy.md](05-security-privacy.md).

- **DPIA.** A data protection impact assessment for aggregated data, signed off before launch (vision amendment decision 8). Whether DPDP requires one for us depends on our classification **[assumption — verify]**; we do it either way.
- **New data classes (Proposed).** AA balances and transactions as a new class above C2, and holdings as a separate class, each with its own key.
- **Data minimisation.** Fetch only the data types each feature needs; keep derived figures and drop raw narrations as soon as categories are set **(Proposed)**; never extract or store counterparty names beyond what categorisation needs.
- **Retention (Proposed).** Raw AA payloads deleted within 30 days of fetch. Categorised transactions kept for 13 months on a rolling basis. Everything deleted within 30 days of consent revocation or account deletion, and out of backups when they expire after 35 days (plan v3 §2d).
- **Encryption scope.** Field-level encryption for all AA-derived data with keys in a KMS, separate keys per data class, and a review of encryption scope as the plan requires.
- **Re-run the VAPT** on the Phase 4 build, with no high or critical finding open before launch, as for the MVP.
- **The employer wall.** Employers never see any aggregated data: no balances, expenses, holdings, scores or goal timelines, not even as suppressed totals **(Proposed; strengthens plan v3 §2d)**. The "What your employer sees and never sees" screen is updated before any user connects an account.
- **Vendors.** The AA partner's processing location and DPA are confirmed at the gate; India-only processing is a requirement, not a finding.

---

## 11. Phase 4 gates, sequencing and risks

### 11.1 Gates

Phase 4 needs all of these (vision amendment decision 8):
1. an AA partner contract and a regulatory opinion;
2. a DPIA for aggregated data;
3. a security uplift, including a re-run VAPT and a review of encryption scope;
4. pricing for the consumer tier;
5. G-L1 sign-off on the investment display and the wellness score.

Phase 4 has no fixed scope or budget in plan v3.

### 11.2 Proposed sequencing

**Proposed (not yet decided):** release in order of risk, smallest first.

1. **Aggregated balances.** Deposit data only. Lowest regulatory risk and highest everyday value.
2. **Goals across all accounts.** Builds on balances.
3. **Expenses and optional budgets.** Adds transaction data and the categoriser.
4. **Wellness score.** Needs balances, transactions and goals.
5. **Read-only investments.** Last, and only with the G-L1 opinion.

```mermaid
flowchart LR
  P0["Phase 0: gates and demand test"]
  P1["Phase 1: build, VAPT, store approval"]
  P2["Phase 2: pilot, 3 cycles"]
  P3{"Phase 3: decide"}
  Stop["Stop or redesign"]
  G4["Phase 4 gates: AA contract, DPIA, security uplift, pricing, G-L1"]
  subgraph P4["Phase 4: all-in-one platform (Proposed order)"]
    S1["1. Aggregated balances"]
    S2["2. Goals across accounts"]
    S3["3. Expenses and budgets"]
    S4["4. Wellness score"]
    S5["5. Read-only investments"]
  end
  Wedge["Stay on the wedge product"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 -->|"Go"| G4
  P3 -->|"Not Go"| Stop
  G4 -->|"All gates pass"| S1
  G4 -->|"A gate fails"| Wedge
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
```

### 11.3 Risks

| # | Risk | Mitigation | Status |
|---|---|---|---|
| 16 | Phase 4 aggregation multiplies privacy and breach impact, or the AA partner terms change | DPIA; security uplift; AA via a regulated partner only; covenant. If a Phase 4 gate fails, stay on the wedge product | Plan v3 §5 |
| P4-a | The wellness score is mistaken for a credit score or read as advice | Published formula; fixed copy; "not a credit score" on every screen; G-L1 sign-off | Proposed |
| P4-b | Users with low scores feel judged and disengage | Neutral bands and colours; trend over level; actions first | Proposed |
| P4-c | Categoriser errors erode trust | User recategorisation; rules reviewed monthly | Proposed |
| P4-d | Dependency on one AA partner (pricing, outages, exit) | Contract exit and data-return terms; design for a second partner | Proposed |
| P4-e | Employer asks for aggregated insights "to improve wellbeing" | Contract and portal design exclude all AA-derived data; the employer wall is non-negotiable | Proposed |
| P4-f | The consumer subscription fails to cover the platform's extra cost | Gate on pricing; ship balances first and measure take-up before building further | Proposed |

---

## 12. Open decisions

| # | Decision | Owner | When |
|---|---|---|---|
| 1 | Which regulated partner supplies AA balances for pilot verification (use of AA is decided) | Founders, with counsel and the statistician | G-V |
| 2 | How Finance 101 may receive AA data: through the FIU partner's systems, as its service provider, or otherwise **[assumption — verify]** | Regulatory counsel | G-V for pilot verification; Phase 4 gate for aggregation |
| 3 | AA partner selection and contract terms, including exit | Founders | Phase 4 gate |
| 4 | Consent defaults: history range, duration, fetch frequency (§3.3, §3.5) | Product founder, privacy counsel | Phase 4 DPIA |
| 5 | Wellness score bands (§6.4), including whether "Steady" should also need 3 months of cover; G-L1 sign-off on the decided formula (§6.3) | Product founder; G-L1 | Before Phase 4 build |
| 6 | Whether protection basics may use AA insurance data, or stay user-declared only | Counsel (G-L1, G-L3) | Phase 4 |
| 7 | Whether the amber investment summary ("x% in equity") is allowed | G-L1 | Phase 4 |
| 8 | On-track tolerance band (10% Proposed) and the "recent saving" window | Product founder | Before MVP build |
| 9 | Consumer subscription price, and which features sit behind it | Founders | Phase 4 pricing gate |
| 10 | Retention periods for AA-derived data (§10) | Privacy counsel | Phase 4 DPIA |
| 11 | Expense categories and the categoriser rule set | Product founder | Phase 4 build |
| 12 | Whether employers see nothing at all from Phase 4, including suppressed totals (Proposed: nothing) | Founders, privacy counsel | Phase 4 gate |
| 13 | Phase 4 sequencing (§11.2) | Founders | After Phase 3 Go |
| 14 | Whether to pursue a licence of our own (for example SEBI investment-adviser registration) | Founders | Later option, not decided |
| 15 | Whether 01-product-overview §4.2 should describe the paid consumer tier as a Phase 4 option as well as a fallback | Product founder | Next docs revision |
