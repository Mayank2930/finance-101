# 03. User journeys

**Purpose:** walk through every MVP journey for Finance 101 (working name), a goal-based savings builder where the employer adds to what you save, step by step, for each role, including the edge cases and the failure paths.

**Source:** plan v3 "Amendment 2026-12-21 (multi-goal)", §3 (MVP spec), §2a (flow, timing, award states), §2b (evidence, high-water mark, binding), §2d (data map, payroll files, recovery design), §2f (eligibility, arms, windows, stopping rules). UX principles come from exploration-summary §1 and §8 and exploration-product §3. Plan v3 wins on any conflict.

Related documents: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md), [09-vision-and-platform.md](09-vision-and-platform.md).

## Ground rules for every journey

- **We never hold money.** Employees move their own money in their own UPI app; the employer pays awards by bulk transfer (P-Bank). See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).
- **Anti-phishing rule:** "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." We never call.
- **Who at the employer sees what** (used everywhere in this document):
  - **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
  - **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus the account number and IFSC once, at beneficiary set-up.
  - **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.
- **One account, many goals.** Each participant nominates one savings account. Goals ("jars") are labels in the app: the user splits the account's balance across them, and whatever isn't split shows as "unallocated". The split is declared by the user and never verified. One bank statement a month still covers everything.
- **The match is on the whole account.** It is paid on total account growth above the high-water mark H, with the same ₹500 cap per cycle, and is never split by goal. The employer funds saving, not specific purchases.
- **Goals are cash savings goals only,** named by the user: a phone, fees, travel, a festival, a wedding, an emergency buffer. No investment, insurance or loan goals, and no product or scheme named for a goal.
- **Goal names are private.** They are free text and personal data. They never appear on the lock screen, never go to the employer, never go into analytics and never go to any model.
- **The coach is scripted:** reviewed flows with fixed buttons. No vouchers, referrals, commissions or product picks.
- **Roles:** Employee; Programme owner (HR); Payroll approver; Ops reviewer; Support.
- **Route:** P-Bank for every efficacy pilot. P-Slip (operational pilots only) and P-Provider (out of MVP) are not drawn here.

---

## 1. Employee onboarding: invite to first save

**Goal:** an invited employee goes from the HR invite to a first save, with the first save as the last onboarding step. Onboarding is resumable: *Proposed (not yet decided; product founder):* baseline review may take up to 1 business day, and the employee comes back to the reveal and first save after a notification.

**Identity trust boundaries (all Proposed (not yet decided); G-L3 and the contract decide):**
- **Eligibility:** the employer issues a per-person, signed, single-use invite code from its HR system, or uploads a minimal file of employee ID, work-email hash, legal name and a tenure-eligible flag. Either record carries its provenance, an expiry, a leaver update and a retention rule. No full staff list ever reaches us. Leavers are notified by employee ID.
- **Name source:** the legal name comes from the employer's eligibility record, never from what the user types. The holder name on the bank-generated statement must match it after normalisation (case, initials, spacing, salutations). A mismatch goes to manual review with a documented reason.

### Steps

| # | Screen | What the employee does | What the system does |
|---|---|---|---|
| 1 | Invite landing | Opens the link from the HR invite and enters (or auto-receives) the invite code | Resolves the employer, its rule version and its enrolment window. Refuses the code outside the 14-day window. *Proposed:* checks the per-person code is signed, unused and unexpired |
| 2 | Phone login | Enters a phone number; the login code auto-fills | Sends the code by SMS (the only SMS use). Starts device binding |
| 3 | Age and work email | Confirms 18+; enters work email and employee ID | Sends a check to the work email. *Proposed:* matches employee ID and work-email hash to the employer's eligibility record |
| 4 | Experience self-attestation | Confirms total full-time experience is 3 years or less | Stores the attestation. Current-employer tenure comes from the employer's eligibility record, not asked here |
| 5 | Layered notice | Reads a short summary; can expand each layer | Shows counsel-approved text (G-L3) |
| 6 | Four consents | Ticks each one separately: terms, sponsorship sharing, research, notifications | Records each consent with its version and time. Notifications can be declined without blocking enrolment; the other three are needed to join the pilot |
| 7 | What your employer sees and never sees | Reads it and taps Continue | See the copy below. This screen comes before any enrolment step |
| 8 | Your goals | Finds an Emergency jar already created; can rename it and pick essential costs from presets to see 1-month and 3-month targets. Sees the coach's suggestion to build a 1-month buffer first. Can add other goals now or later (name, target amount, optional date; no photo), or skip. Sees the employer's payday (fixed, not editable); picks a plan amount from presets and may set a reminder day and time | Targets are worked out on the device. The buffer suggestion never blocks other goals. Payday P_k comes from the employer's pay calendar; the reminder preference is stored separately and never changes P_k, T_k or any deadline. No proposed amount from salary (an amber item in the SEBI matrix). Investment, insurance and loan goals are refused with a neutral line |
| 9 | Nominate account | Enters a savings account in their own name that is not the salary account | Name match against the legal name from the employer's eligibility record (*Proposed*, see above); a mismatch goes to manual review. One participant per account (keyed hash of account number and IFSC). Builds the UPI destination from the verified account details where the user's UPI app supports account number and IFSC **[assumption — verify]**. A VPA is accepted only through the binding method that passes G-V |
| 10 | Baseline statement | Downloads a bank-generated PDF statement and uploads it | Strips metadata. Queues it for Ops review: masked account number matches, holder name, date range, closing balance and transactions. Single-line crops are rejected |
| 11 | Waiting for check | Sees "We're checking your statement" | Ops reviewer accepts or rejects (see journey 6). On acceptance, H_0 is set to the baseline adjusted balance AB |
| 12 | Randomisation reveal | Opens the app after a "Your plan is ready" notification | The concealed allocation service reveals arm A, B or C. The reveal is logged |
| 13 | Plan screen for the arm | Reads what their plan includes | Arm-specific copy (see the screen inventory) |
| 14 | First save | Taps [Move ₹X] and completes the transfer in their UPI app (Android) or copies details (iOS), then marks [Done] and confirms which goal it is for | Records the self-report and the declared allocation. *Proposed (not yet decided; product founder):* the first save defaults to the Emergency jar. Only statement evidence counts towards awards, and the award never depends on the allocation |

### "What your employer sees and never sees" (copy direction)

- **HR and your managers see:** only totals for groups of at least 25 people. They never see whether you enrolled.
- **Your payroll team sees** (authorised payroll staff only, with your consent): your name, employee ID, the type and gross amount of each award it pays you, and a beneficiary reference. Once, when it sets up payments, it also sees your account number and IFSC.
- **No one at your employer ever sees:** your balance, transactions, withdrawals, statements, debts, or how you use the app.
- **Plain disclosure:** payroll may be able to work out which group you are in from the award lines. The research consent says this too.
- **Your account is yours.** It continues free if you leave your employer.

### Onboarding flow

```mermaid
flowchart TD
    Invite["Open HR invite link and invite code"] --> Window{"Valid code inside 14-day enrolment window?"}
    Window -->|"No"| Closed["Invalid code or enrolment closed message"]
    Window -->|"Yes"| Login["Phone login with auto-filled code"]
    Login --> Age{"18+ and work email verified?"}
    Age -->|"No"| Decline["Polite decline and consumer waiting list"]
    Age -->|"Yes"| Exp{"Self-attested experience 3 years or less?"}
    Exp -->|"No"| Decline
    Exp -->|"Yes"| Notice["Layered notice"]
    Notice --> Consents["Four separate consents"]
    Consents --> Req{"Terms, sharing and research consents given?"}
    Req -->|"No"| Exit["Cannot join the pilot - explain and offer waiting list"]
    Req -->|"Yes"| Sees["What your employer sees and never sees"]
    Sees --> Jar["Emergency jar created by default"]
    Jar --> Buffer["Coach suggests a 1-month buffer first"]
    Buffer --> MoreGoals{"Add other goals now?"}
    MoreGoals -->|"Yes"| AddGoals["Name goals, targets and optional dates"]
    MoreGoals -->|"Later"| Nominate
    AddGoals --> Nominate["Nominate own savings account (not salary)"]
    Nominate --> Match{"Name match and account not already used?"}
    Match -->|"No"| Fix["Explain and retry with another account"]
    Fix --> Nominate
    Match -->|"Yes"| Baseline["Upload baseline bank statement"]
    Baseline --> Wait["Resumable wait for baseline review"]
    Wait --> Review{"Ops review accepts?"}
    Review -->|"No"| Reupload["Reason shown and re-upload"]
    Reupload --> Baseline
    Review -->|"Yes"| Reveal["Randomisation reveal (A, B or C)"]
    Reveal --> Plan["Plan screen for the arm"]
    Plan --> First["First save via UPI"]
    First --> Alloc["Declare which goal the save is for"]
```

### Edge cases and failure paths

- **Ineligible invitee** (under 18, failed work-email check, experience over 3 years): a polite decline that never says "you failed", plus the waiting list for a later consumer launch. No free app in the MVP.
- **No second savings account:** can't join the research pilot. The app says so without naming any bank. The share excluded is measured and reported (§2f).
- **Name mismatch:** the employee sees what didn't match and can retry. *Proposed (not yet decided):* a reviewer-assisted fallback using the statement's holder name.
- **Account already nominated by someone else:** rejected without saying whose; repeats are flagged for Ops.
- **Baseline statement rejected:** the reason is shown with a one-line fix. If the window closes before acceptance, the employee is not randomised.
- **First save fails or is skipped:** onboarding still completes, with no guilt copy.
- **User skips the buffer and starts with another goal:** allowed. The coach makes the suggestion once and doesn't repeat it as a nag.
- **User tries an investment, insurance or loan goal:** a neutral line says goals here are for cash savings, and the user can name a cash goal instead. No product is suggested.

---

## 2. Employee: the monthly payday loop

**Goal:** a few-second habit on payday, then one statement upload a week later.

### Steps

1. **Payday nudge (P_k).** P_k is the employer's payroll date from its pay calendar; the employee can't change it. A local notification fires on P_k, at the reminder day and time the employee chose if they set one. That preference moves only the notification, never P_k, T_k, files or research windows. The lock screen shows "It's payday" and no amount or name.
2. **Nudge sheet.** The app shows three buttons: [Move ₹X] (the plan amount), [Half] and [Skip]. Skip is a normal choice and gets a neutral reply. The sheet shows the planned split across goals inside the app (never on the lock screen).
3. **Hand-off.**
   - **Android:** the app opens the user's UPI app with the destination built from the verified account details and the amount filled in. The employee approves with their UPI PIN inside the UPI app. We never see it.
   - **iOS:** the app shows the account details and the amount to copy, and the employee pays from their UPI or bank app.
4. **Return.** Back in the app, the employee taps [Done], [It failed] or [Later].
   - **Done:** a short acknowledgement, and the self-reported *habit streak* updates. *Proposed (not yet decided; product founder):* this habit streak is a UI feature only. It is separate from the *verified contribution* metric used in analytics, which updates only on accepted statement evidence (see [07-pilot-and-analytics.md](07-pilot-and-analytics.md)).
   - **It failed:** the scripted help says the bank and UPI app own the failure, suggests trying again later, and repeats the anti-phishing rule.
   - **Later:** one follow-up reminder inside the weekly limit and outside quiet hours.
   - **Allocate the save (after Done):** the employee confirms or edits how the amount splits across goals. *Proposed (not yet decided; product founder):* the default split is the one saved on the goals screen, or all to one goal if only one exists. The split is user-declared and never verified; anything not split shows as "unallocated". It has no effect on awards.
5. **Cutoff (T_k = P_k + 7).** The balance at T_k is the one that counts. *Proposed (not yet decided):* a reminder on T_k + 1 asking for the statement.
6. **Cycle statement upload (due T_k + 5).** A guided upload of a bank-generated statement covering T_k. Metadata is stripped. At T_3 the app asks for one statement running from the baseline to T_3.
7. **Review and award (by T_k + 10).** Ops reviews it. The ledger works on the whole account, not on goals, and computes G_k = AB at T_k − H_{k−1}; Match_k = min(₹500, 50% × max(0, G_k)); H_k = max(H_{k−1}, AB at T_k).
8. **Award shown.** Arms B and C see the gross award and the expected pay date: "₹X from your employer, before tax". An expected net figure appears only if payroll supplies an authoritative calculation. Otherwise: "Tax is deducted as your payroll applies it". Arm A sees that the statement was accepted and their progress. Their ₹1,000 participation payment is shown as due at T_3 and paid in the first P-Bank run after T_3, provided they are still randomised and haven't withdrawn from the research on that date (*Proposed* withdrawal rule, see 3e).
9. **Paid (P_{k+1}).** The award arrives in the nominated account with the programme narration. The app shows "Paid" once the bank confirms (state `credited`). That credit is excluded from AB, so the employer's money never counts as the employee's saving.

### Award states in user language

The ledger states are exactly those in plan v3 §2a. The wording below is *Proposed (not yet decided)*; counsel signs off final copy.

| Ledger state | What the employee sees |
|---|---|
| `computed` | "Working out your award" |
| `held` | "On hold: we need to check something" plus the reason in plain words (evidence flag, leaver check or account-change hold) |
| `awarded` | "₹X from your employer, before tax. Expected on [date]" |
| `in_file`, `approved`, `payslip_recorded`, `transfer_initiated`, `pending` | "With your payroll team" |
| `failed_retry_due` | "The transfer didn't go through. Your payroll will try again in the next run. You still get it" |
| `alt_account_required` | "We need another account in your name to pay you. The amount is still owed to you" |
| `credited` | "Paid" |
| `paid_in_final_settlement` | "Paid with your final settlement" |
| `rejected` | "Payroll sent this back. We're fixing it" |
| `superseded` | Hidden; the corrected line is shown |
| `lapsed` | Shown only if G-L2 allows lapse for that award type, with the reason |
| `recovered` | "An overpayment was recovered", with the amount and date |

### Payday loop sequence

```mermaid
sequenceDiagram
    participant E as Employee
    participant A as App
    participant U as UPI app
    participant B as Bank
    participant S as Our backend
    participant P as Payroll
    Note over A,P: P_k comes from the employer pay calendar - reminder time is a user preference only
    A->>E: Local notification - It's payday (no amount or goal name)
    E->>A: Taps Move plan amount, Half or Skip
    alt Android
        A->>U: Opens UPI intent to verified account with amount
        E->>U: Approves with UPI PIN (never seen by us)
        U->>B: Transfer to nominated savings account
        U-->>A: Returns to app
    else iOS
        A->>E: Shows account details and amount to copy
        E->>U: Pays manually in UPI or bank app
        U->>B: Transfer to nominated savings account
    end
    E->>A: Marks Done, It failed or Later
    E->>A: Confirms split across goals (user-declared)
    A->>S: Self-report and allocation recorded (not evidence)
    Note over E,S: Cutoff T_k is payday plus 7 days
    E->>B: Downloads statement covering T_k
    E->>A: Uploads statement by T_k plus 5
    A->>S: Statement with metadata stripped
    S->>S: Ops review, then high-water award on total account growth
    S-->>A: Award shown as gross amount with tax caveat
    S->>P: Award lines in monthly file via portal
    P->>B: Bulk transfer with programme narration on P_k+1
    B-->>E: Credit lands in nominated account
    P->>S: Status file upload
    S->>S: Reconcile and mark credited
    S-->>A: Award shown as Paid
```

### Edge cases and failure paths

- **Late evidence:** accepted until T_{k+1}, paid a cycle later and flagged. If T_k can't be read, cycle k earns nothing and growth is measured at the next cutoff. T_3 evidence is accepted until T_3 + 14, then counts as missing.
- **Lump sum above the cap:** only ₹500 is matched; nothing carries forward.
- **Payout returned:** `failed_retry_due`, one retry next run; Credits_t falls when the return posts, so AB is unchanged. A second failure moves to `alt_account_required`.
- **File misses the cut-off:** rolls to the next run; the award stays dated to cycle k and the app updates the date.
- **Evidence flagged:** the line is `held`; the employee is asked for a fresh statement, never accused.
- **Several skipped months:** no loss alerts. *Proposed (not yet decided):* the habit streak allows one flex month every six months.

---

## Goals: create, allocate, reach and reset

These journeys apply in every arm. Goals change what the employee sees and plans; they never change awards, which follow total account growth above H.

**Data model (Proposed (not yet decided); see [04-architecture.md](04-architecture.md)):** a `Goal` (participant, name, type emergency or custom, target, optional date, status active, reached or archived, timestamps); a `GoalAllocation` holding user-declared amounts per goal; and the existing account-level AB and H, with `programme_year` on H.

### G1. Creating, editing and allocating goals

1. **Goals screen → Add goal.** The employee names a cash savings goal (a phone, fees, travel, a festival, a wedding), sets a target amount and, optionally, a target date. No photo.
   - **Timeline status.** A goal with a target date shows "on track", "behind" or "ahead", worked out on the device from the user's own recent saving into that goal and its target. It appears in the app only, never as an alert or notification, and never with a nudge to save more. This is arithmetic on the user's own inputs, so it is green in the matrix. *Proposed (not yet decided; product founder):* "recent saving" means the average declared allocation to the goal over the last 3 cycles; with fewer than 2 cycles of history the goal shows "not enough data yet".
2. **Coach suggestion.** If the Emergency jar is below a 1-month buffer, the coach says once, for example: "Many people build a 1-month buffer first. Want to keep some going there too?" [Yes, split it] [Not now]. It never blocks the new goal.
3. **Edit.** Name, target and date can change at any time. Archiving a goal returns its allocation to "unallocated".
4. **Allocate.** The employee moves amounts between goals on a simple split screen. Anything left over shows as "unallocated". *Proposed (not yet decided; product founder):* the split can't exceed the last verified balance plus self-reported saves since then.
5. **After each accepted statement** the app shows the verified account total next to the declared split. *Proposed (not yet decided; product founder):* if the verified total falls below the declared split, the app asks the user to update the split, in neutral words and without asking why.
6. **Refused goal types:** investment, insurance and loan goals, and any product or scheme named for a goal (red in the SEBI matrix). The coach may suggest an order across the user's own goals only after counsel review, because that is amber.
7. **Analytics (Proposed):** a `goal_created` event carries the goal type only, never the name; `goal_reached` and `goal_archived` carry no amounts. See [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

### G2. Reaching a goal and spending it

1. The employee buys the thing (the phone, the fees, the trip) from the nominated account, outside the app.
2. In the app they tap **[I reached this goal]**. This is user-declared: no receipt, no proof, no question.
3. The app celebrates the completed goal, moves it to "Reached" and clears its allocation.
4. Awards already earned are never reduced or clawed back. The next statement shows a lower balance; that is expected.
5. The high-water explainer (G3) tells the employee plainly when new saving starts earning the match again.
6. If the balance drops and the employee marks nothing, the app treats it as a withdrawal (3a): no question, no alert.
7. Employer reports may show counts of goals reached, but only as suppressed totals (minimum cell 25). The employer never sees goal names, types or amounts for any person.

```mermaid
flowchart TD
    Create["Create goal - name, target, optional date"] --> Check{"Cash savings goal?"}
    Check -->|"No"| Refuse["Neutral refusal - investment, insurance and loan goals not allowed"]
    Refuse --> Create
    Check -->|"Yes"| Buffer{"Emergency jar below 1-month buffer?"}
    Buffer -->|"Yes"| Suggest["Coach suggests buffer once - never blocks"]
    Buffer -->|"No"| Active["Goal active"]
    Suggest --> Active
    Active --> Allocate["Payday saves split across goals (user-declared)"]
    Allocate --> Active
    Active --> Reached["User marks goal reached after spending"]
    Reached --> Celebrate["Celebrate - allocation cleared, no match clawed back"]
    Active --> Archive["Archive goal - allocation back to unallocated"]
    Celebrate --> Reset["Match restarts above H, which resets each programme year"]
```

### G3. Programme-year reset of H, in user language

**Rule (plan v3 §2b):** within a programme year, H only rises. At each annual renewal, H resets to the adjusted balance at the previous programme year's last accepted cutoff. Growth from there to the new year's first cutoff earns a match as normal. The 3-cycle pilot sits inside one programme year, so it is unaffected.

*Proposed copy:* "Your employer adds to new saving above your highest balance this year. When a new programme year starts, the starting point resets to where your savings stood at the end of last year. So if you spent money on a goal, what you save from then on can earn again straight away."

**Worked example (arm B terms, ₹500 cap a cycle; illustrative numbers).**

| When | What happens | AB | H | Match |
|---|---|---|---|---|
| Year 1, earlier cutoff | The employee's savings reach their highest point | ₹10,000 | ₹10,000 | As earned |
| Year 1, last accepted cutoff | Spends it all on a goal and marks the goal reached | ₹0 | ₹10,000 | 0; nothing clawed back |
| Renewal | H resets to AB at year 1's last accepted cutoff | — | ₹0 | — |
| Year 2, first cutoff | Saved ₹1,000 | ₹1,000 | ₹1,000 | G = ₹1,000, match ₹500 |

Without the reset, this employee would earn nothing until their balance passed ₹10,000 again.

### G4. What the progress screen shows

- Each goal's declared amount against its target, the "unallocated" amount, and the verified account total from the last accepted statement.
- For goals with a target date, the status "on track", "behind" or "ahead", with the date and the monthly amount the user's own arithmetic says is needed. In the app only; never pushed as an alert. "Behind" is stated neutrally, with options to change the date or amount, and no loss or guilt language.
- For the Emergency jar, milestones at 1 and 3 months of essential costs.
- For arms B and C, one line on where the match starts again: "Matching starts again above ₹X" (the current H), and the date of the next programme-year reset if one applies.

---

## Grow your money: learn, calculate, hand off

**Source:** plan v3 "Amendment 2026-12-21 (growing money)", the "Growing money" row of the §2c matrix, and §3 items 8 and 8a. Finance 101 teaches, gives tools and hands off. It never advises or sells. The covenant is unchanged: no commissions, referrals or product placement, so this help has no conflict of interest. G-L1 must confirm that the content, calculators and hand-off stay outside SEBI's investment-adviser and research-analyst rules, and comply with any rules on associating with unregistered entities **[assumption — verify]**.

### GR1. Growth lessons

1. **Lessons → Grow your money.** Short, reviewed, dated lessons in English and Hinglish on inflation, interest, compounding, FDs and RDs, mutual funds and SIPs, risk and time horizon, and how to check that a platform or adviser is SEBI-registered.
2. Each lesson states facts and carries an "as of" date. It names no product, fund, bank or platform.
3. Lessons end with one fixed button, such as [Try the calculator] or [Back to my goals]. Off-script questions get the fixed boundary answer.
4. Available to every arm equally, from the start.

### GR2. The three calculators

1. **Grow your money → Calculators.** Three calculators, all worked out on the device:
   - **Inflation:** what inflation does to a sum over a number of years;
   - **Compounding and SIP:** how a lump sum or a monthly amount could grow;
   - **Goal by date:** how much a goal needs each month to reach its target by its date.
2. **The user enters the rates.** If a field shows an example rate, it is labelled "Illustration only, not a forecast". Any screen that shows returns also says "Past returns don't guarantee future returns".
3. **Inputs stay on the device.** *Proposed (not yet decided; G-L3):* calculator inputs and results are never sent to us. Analytics records only `calculator_used` with the calculator type, never amounts or rates.
4. **Goal by date** may read a goal's target and date from the user's own goals on the device, and its result is a suggestion the user can accept as their plan amount, or not. *Proposed (not yet decided; G-L1):* this is shown as the user's own arithmetic, not a recommendation, because suggesting how much to invest from the user's data is amber.
5. Available to every arm equally, from the start.

### GR3. "Ready to grow": unlock, checklist and hand-off

1. **Unlock.** The path unlocks once the user's own 1-month buffer exists. *Proposed (not yet decided; product founder):* "exists" means the verified account total at the last accepted cutoff covers 1 month of the essential costs set on the Emergency jar, since goal splits are never verified.
2. **Pilot hold-back.** For research participants the ready-to-grow prompts stay off until after T_3, so moving money out to invest doesn't depress the measured outcome. Lessons and calculators are not held back. The registration discloses this, and the statistician confirms it at G-S.
3. **Checklist.** The user ticks through four items, each with a short lesson link:
   - my 1-month buffer is in place;
   - my goals are funded the way I want;
   - I understand the risk and my time horizon;
   - I'll choose a regulated platform myself and check it is SEBI-registered.
4. **Hand-off.** The last screen says: "Invest on a SEBI-registered platform or with an adviser of your own choice. Check the platform is SEBI-registered. We don't recommend, link to or earn from any platform." No links, names, rankings or allocations.
5. **Analytics:** `ready_to_grow_unlocked` and `ready_to_grow_viewed` only, with no amounts.

### GR4. Moving money out to invest

1. The user moves money from the nominated account to a platform they chose, outside the app.
2. It is an ordinary withdrawal: never questioned, never claws back a match, and earns nothing. It doesn't lower H within the programme year (3a, G3).
3. We don't track holdings held elsewhere, and investment goals stay red: there is no "investment" goal type.
4. *Proposed (not yet decided; product founder):* if the user marks a goal reached because they invested it, the app celebrates it like any other goal reached (G2).

### Ready-to-grow flow

```mermaid
flowchart TD
    Learn["Growth lessons and calculators - all arms, from the start"] --> Research{"Research participant before T_3?"}
    Research -->|"Yes"| Hold["Ready-to-grow prompts held back until after T_3"]
    Hold --> Learn
    Research -->|"No"| Buffer{"Verified 1-month buffer in place?"}
    Buffer -->|"No"| Save["Keep saving - buffer suggestion only"]
    Save --> Learn
    Buffer -->|"Yes"| Unlock["Ready to grow unlocked"]
    Unlock --> List["Checklist - buffer, goals funded, risk understood, choose a regulated platform"]
    List --> Handoff["Hand-off - invest on a SEBI-registered platform of your own choice, no links or names"]
    Handoff --> Out["User moves money out to invest"]
    Out --> Withdrawal["Treated as an ordinary withdrawal - no question, no clawback, no match"]
```

---

## 3. Employee: life events

### 3a. Withdrawal and rebuild

1. The employee takes money out of the account, for any reason, including to invest elsewhere (GR4). The app learns this only from the next statement; we never question it. If it was for a goal, the employee can mark that goal reached (G2).
2. The app replies: "This is what it's for."
3. The progress screen explains the high-water mark in plain words. *Proposed copy:* "Your employer matches new growth across all your goals. Your savings' highest point so far this year is ₹X. When you put money back, it rebuilds your goals, but the match starts again once you pass ₹X. Nothing you've already earned is taken back."
4. Withdrawals never reverse an earned award and never lower H within a programme year. Money withdrawn and put back can't earn twice.

Worked example (arm B, from plan v3 §2b): the employee saves ₹500 by T_1 (match ₹250, H ₹500), withdraws ₹500 by T_2 (no match, H stays ₹500), puts ₹500 back by T_3 (no match, because the balance only returned to ₹500). Saving any more above ₹500 earns a match again.

The research outcome (AB at T_3 minus baseline AB, for the whole account) is separate and doesn't use H or goals; goal-level data is exploratory only. See [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

### 3b. Changing the nominated account

1. **Settings → Change account.** The employee enters the new account, which must be in their own name and not the salary account.
2. **Re-verification:** name match, destination binding as at onboarding, and a baseline statement for the new account (B_new).
3. **7-day hold.** The change takes effect only after 7 days. The old device and the registered email are told straight away, so a hijacker can't change the account quietly.
4. **Statement from the old account** up to the change date. If it is supplied and the transfer from old to new appears on the new statement, AB carries over (the old account's AB is frozen and added). If either is missing, the new account starts fresh: H_new equals AB_new at verification.
5. **Payroll tasks.** The Payroll approver gets a task to add the new beneficiary (journey 5) and to deactivate the old one within 30 days, and to confirm both.
6. **Award lines during an account change.** *Proposed (not yet decided; G-L2 and G-L3 decide):*

| Line state when the change is requested | What happens |
|---|---|
| Not yet in a file (`computed`, `held`, `awarded`) | Held with the reason "account-change hold" until the new account is verified, then paid to the new account |
| `in_file` or `approved`, not yet initiated | Payroll is asked to pull them. Pulled lines are `superseded` and re-issued to the new account. If payroll can't pull them, they are paid to the old verified account, unless the change is flagged as possible takeover (raised through recovery, or reported by the user); then payroll must pull them |
| `transfer_initiated` or `pending` | Completes to the old account; it can't be recalled |
| Returned transfer | `failed_retry_due`, retried to the new account once it is verified |

The rule in 3c that payouts continue to the already verified account covers device or number recovery only. It does not govern account changes.

### 3c. Lost device or new number

- **Lost device, same number:** log in on the new device with a login code. The app is read-only for 72 hours. The account and VPA can't change for 7 days. The old device and the registered email are told. Payouts keep going to the account already verified.
- **New number, old device still available:** request the change from the old device.
- **New number, old device gone:** use the web recovery form. It needs a code sent to the registered email and a fresh bank statement showing the holder name. An Ops reviewer works it from the scripted checklist (journey 6). The old number is told. Recovery is never done by phone.

```mermaid
sequenceDiagram
    participant E as Employee
    participant N as New device or web form
    participant S as Our backend
    participant O as Old device and email
    participant R as Ops reviewer
    alt Same number
        E->>N: Logs in with login code
        N->>S: Bind new device
        S->>O: Notice of new device login
        S-->>N: Read-only for 72 hours
        S->>S: Block account and VPA changes for 7 days
    else New number without old device
        E->>N: Opens web recovery form
        S->>O: Code sent to registered email
        E->>N: Enters email code and uploads fresh statement
        N->>S: Recovery request queued
        S->>R: Checklist task
        R->>S: Checks holder name and statement, logs each step
        alt Checks pass
            S->>O: Notice sent to old number
            S-->>N: New number bound, read-only and change limits apply
        else Checks fail
            S-->>N: Recovery refused with reason and next step
        end
    end
    Note over S: Payouts continue to the already verified account
```

### 3d. Leaving the employer

1. The employer sends a leaver update by employee ID against its eligibility record, with the last working day (a manual update in Phase 2). *Proposed:* HR sends it for all leavers, so it doesn't reveal who enrolled.
2. Awards already earned, and any participation payment due under the 3e rule, are paid in final settlement (state `paid_in_final_settlement`). Lines under review are `held` with the reason "leaver check".
3. No new awards for cycles that close after the last working day.
4. The app tells the employee what is owed, by whom, and when.
5. The account continues free. The employer link is removed 90 days later. Research participants keep what they've earned.

### 3e. Downloading or deleting data

1. **Settings → Data download** gives the employee their own data. *Proposed (not yet decided):* delivered in-app, never by email attachment.
2. **Settings → Delete my account.** The app shows what is deleted, what is kept and why: ledger values and keyed hashes needed for payroll and legal records, audit logs (kept at least 1 year as personal data), and any research data kept under the withdrawal rule below.
3. Account data, including goal names and allocations, is erased within 30 days. Evidence images follow the retention rule. Backups age out within 35 days, and any restore replays the deletion log.
4. **Consent withdrawal** is separate per consent. Withdrawing research consent does not close the coaching account.

**Research withdrawal rule.** *Proposed (not yet decided; the ethics committee and G-L3 decide; uncertain):*
- Withdrawal stops all future research collection and use.
- Data already collected stays in the pseudonymised research set only if the consent said so and the ethics committee approves. Otherwise it is deleted and the linking key destroyed.
- Arm A's participation payment becomes due at T_3 to participants still randomised and not withdrawn on that date. Someone who withdraws before T_3 is not paid it. Someone who leaves the employer before T_3 without withdrawing is paid it in final settlement.
- Leaving the employer is not withdrawal from the research.
- The consent copy, the award states, the support scripts and the retention jobs all use this same rule.

*Proposed (not yet decided):* if award lines are still outstanding, the app explains that the employer still owes them, and a beneficiary-deactivation task is raised at once.

### 3f. Disputes

The employee raises a dispute in the app. It is answered within 5 business days. We own the calculation, payroll owns payment execution, and the banks own UPI failures. The answer says plainly which party is responsible.

---

## 4. Programme owner (HR): contract to reports

1. **Contract.** Order form with the plan-rule version, eligible headcount by pay band, invitation commitment (at least 400 per employer), randomisation, secured budgets for match, starter, participation payments and on-cost, and payroll dry-run terms. Contracts are manual in Phase 2. See [01-product-overview.md](01-product-overview.md).
2. **Portal set-up.** Programme owner and Payroll approver accounts, each with MFA. The two roles see different things.
3. **Payroll dry run** with fake data before enrolment (journey 5).
4. **Eligibility record.** *Proposed (not yet decided; G-L3 and the contract decide):* HR issues per-person signed, single-use invite codes from its HR system, or uploads the minimal eligibility file described in journey 1. No full staff list reaches us.
5. **Invite campaign.** During the 14-day enrolment window (starting the day after a payday), HR sends our generic invite with each person's code to tenure-eligible staff. Sponsorship stays voluntary and outside management processes.
6. **Aggregate reports** (PDF in Phase 2): suppressed totals only, minimum cell size 25, enforced in code; pay-band results pooled across employers. The fixed report schema and further suppression rules are in [07-pilot-and-analytics.md](07-pilot-and-analytics.md). Views and exports are logged, and each employer gets a monthly report of its own access.
7. **HR and managers never see who enrolled.** No employer role ever sees balances, transactions, withdrawals, statements, debts, or individual app usage or engagement. If HR ever needs an enrolment list, that is an open decision for G-L3 and the contract.

**Failure paths:** a manager or HR asking for individual data is refused under the contract and portal roles (access outside authorised payroll roles is a stopping-rule trigger); 2 or more credible reports of pressure to enrol pause enrolment or matches; low enrolment activates the reserve fourth employer.

---

## 5. Payroll approver: beneficiaries, files and reconciliation

### 5a. Beneficiary set-up and deactivation

1. The portal raises a set-up task for each enrolled participant. *Proposed (not yet decided):* tasks are raised for every randomised participant in all arms, so set-up doesn't reveal the arm, and early enough for arm C's starter in the first payroll after enrolment.
2. The approver opens the task inside an MFA-authenticated portal session and passes a step-up authentication. The task shows name, account number, IFSC and employee ID. *Proposed (not yet decided; G-L3 and the contract decide):* the details are shown once, expire after 48 hours, never appear in URL parameters, are never cached (no-store), and every view is audit-logged. Never by email.
3. The approver adds the beneficiary in the employer's bank portal and confirms in our portal.
4. **Deactivation:** within 30 days of programme exit or an account change, the approver deactivates the old beneficiary and confirms. Overdue tasks escalate. *Proposed (not yet decided):* escalation goes to the contract's named payroll contact, never to HR or managers, so it doesn't reveal who enrolled.

### 5b. Monthly file, status and reconciliation

1. After review and award (by T_k + 10), the portal shows the file is ready.
2. The approver generates the file on demand. The link lasts 48 hours, works once per approver and is watermarked. The file carries employee ID, name, cycle, award type, gross amount and beneficiary reference. It carries no account numbers.
3. Before approving, the approver confirms the previous file was deleted.
4. The approver approves before cut-off C_{k+1}. Lines move to `approved`. Lines rejected for a reason move to `rejected` and get a corrected line.
5. Payroll records the gross line on the payslip for TDS (per G-L2) and pays by bulk transfer with the programme narration on P_{k+1}.
6. The approver uploads the bank status file by P_{k+1} + 3 business days. We parse it and delete it.
7. Reconciliation runs. Any gap blocks the next file until resolved.

```mermaid
flowchart TD
    Ready["File ready after review by T_k plus 10"] --> Gen["Approver generates file (48h, one-time, watermarked)"]
    Gen --> Prev{"Previous file deletion confirmed?"}
    Prev -->|"No"| ConfirmDel["Confirm deletion first"]
    ConfirmDel --> Prev
    Prev -->|"Yes"| Check["Check lines against payroll"]
    Check --> Reject{"Any line to reject?"}
    Reject -->|"Yes"| Rej["Mark rejected with reason - corrected line follows"]
    Reject -->|"No"| Cut{"Before payroll cut-off C_k+1?"}
    Rej --> Cut
    Cut -->|"No"| Roll["Rolls to next run (paid P_k+2)"]
    Cut -->|"Yes"| Approve["Approve file"]
    Approve --> Pay["Payslip line recorded and bulk transfer with narration"]
    Pay --> Status["Upload bank status file by P_k+1 plus 3 business days"]
    Status --> Recon{"Reconciliation invariants hold?"}
    Recon -->|"Yes"| Done["All states reconciled, next file unblocked"]
    Recon -->|"No"| Block["Exception raised - next file blocked"]
    Block --> Resolve["Ops and payroll resolve the gap"]
    Resolve --> Recon
```

### 5c. Reconciliation exceptions

| Exception | What happens |
|---|---|
| First failure or return | `failed_retry_due`; one retry in the next run |
| Second failure | `alt_account_required`; the employee verifies another account in their own name; the amount stays owed |
| Bank hasn't confirmed | Stays `pending`; chased at the status deadline |
| File total doesn't match line totals | Next file blocked until fixed |
| Overpayment | `recovered` only as G-L2 allows; a correction posts a negative entry and a new line, never an edit |
| Employer misses a payment | Escalated under the contract; participants are told plainly what is owed and by whom |

More than 2% of award lines wrong in a cycle triggers a pause (stopping rule). See [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) for the invariants.

---

## 6. Ops reviewer and Support

### 6a. Evidence review queue

1. The reviewer opens the next item. The viewer is no-download and watermarked, and masks counterparties where the format allows. Arm labels are hidden (blinding is partial under P-Bank).
2. Global duplicate detection has already run: file hashes, image fingerprints, keyed hashes of transaction references.
3. Checks: masked account number, holder name, date range covering the cutoff, closing balance and transactions; no crops.
4. The reviewer records the T_k balance and employer credits with the programme narration. The ledger computes AB, G_k and the award.
5. **Accept, reject with a reason code, or flag.** A second reviewer checks flags. Seeded items with known answers enter monthly in Phase 2. Every action is audit-logged; alerts fire on queue age.

### 6b. Recovery checklist (scripted, never by phone)

1. Confirm the email code was entered.
2. Check the fresh statement: the holder name matches the legal name on the employer's eligibility record (*Proposed*, journey 1), and the account is the nominated one.
3. Check duplicate and fraud signals.
4. Approve or refuse; log each step.
5. Confirm the old number was notified and the read-only and change limits are applied.
6. The recovery statement is deleted 30 days after the case closes.

### 6c. Support

- In-app only, using the anti-phishing rule above: support never asks for the login code or for any bank or UPI OTP, PIN or password. Disputes are answered within 5 business days with the responsible party named.
- Off-script money questions get the fixed answer: "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees."
- Reports of pressure to enrol, or of borrowing in order to save, go to the safety review (stopping rules).
- Ticket text is kept 1 year after closure; evidence images never go into tickets.

---

## Coming in Phase 4 (Proposed)

Finance 101's long-term vision is each user's all-in-one personal-finance app. Savings is the wedge: Phases 0–3 are unchanged, and the platform is Phase 4, built only after Phase 3 says Go. Phase 4 has no fixed scope or budget yet. It needs an Account Aggregator (AA) partner contract and a regulatory opinion, a DPIA for the aggregated data, a security uplift, consumer-tier pricing, and G-L1 sign-off on the investment display and the wellness score. Full detail is in [09-vision-and-platform.md](09-vision-and-platform.md). The journeys below are an outline only, all *Proposed (not yet decided)*.

- **Connect bank accounts through AA consent.** The user grants consent in the AA flow, through a regulated partner; only regulated financial-information users can receive AA data **[assumption — verify]**. We never read SMS or scrape screens. The user can see and revoke each consent.
- **View all balances.** Every connected account's balance in one place, alongside goals with timelines and on-track plans across all accounts.
- **Review expenses.** Categorised transactions from AA data, which the user can recategorise. No spending nudges or guilt.
- **View investments, read-only.** The user's own holdings from AA data. No naming, ranking or recommending of any holding (red in the matrix); G-L1 must confirm before Phase 4 **[assumption — verify]**.
- **See the wellness score and how to raise it.** A transparent score from 0 to 100 with a published formula. Its inputs are months of emergency cover, savings rate, debt-to-income, goal progress and protection basics. Ways to raise it are generic, with no product recommendations, and it is never called or shown as a credit score.

The covenant is unchanged: no data sales, no commissions, no ads. From Phase 4 an optional consumer subscription may sit alongside employer fees.

---

## Screen inventory

| Screen | Purpose | Arm differences |
|---|---|---|
| Invite landing | Resolve employer and window | None |
| Phone login | Login code, device binding | None |
| Age and work email | 18+ and employment check | None |
| Experience self-attestation | Segment filter | None |
| Decline and waiting list | Polite exit for ineligible invitees | Not randomised |
| Layered notice and four consents | Separate, versioned consents | None (randomisation explained in research consent) |
| What your employer sees | Access statement (HR: totals only; payroll: award lines), before enrolment | None |
| Your goals (onboarding) | Emergency jar by default (costs, 1- and 3-month targets), 1-month buffer suggestion, optional other goals, employer payday (read-only), plan amount, reminder preference | None |
| Goals list and goal detail | Create, edit, archive goals; declared amount vs target; optional target date with "on track", "behind" or "ahead" (in-app only, no alerts); "unallocated" | None |
| Allocate split | Split a save or the balance across goals (user-declared) | None |
| Goal reached | Celebrate a user-declared completed goal | B and C add "matches already earned are yours" |
| Programme-year explainer | Where the match starts again and when H resets | B and C only |
| Nominate account | Own non-salary account, name match, binding | None |
| Baseline statement | Evidence for H_0 and research baseline | None (before randomisation) |
| Randomisation reveal | Show assignment after baseline accepted | A, B or C |
| Plan screen | What the plan includes | A: reminders plus ₹1,000 participation payment after T_3. B: 50% match on growth above the previous high, up to ₹500 a cycle. C: as B plus a ₹500 starter in the first payroll |
| Home and progress | Goal progress, verified account total, Emergency jar milestones, self-reported habit streak (Proposed) | B and C also show awards and their states. A shows the participation payment date |
| Payday nudge sheet | [Move ₹X] [Half] [Skip], with the planned goal split shown in-app | None |
| UPI hand-off / copy details | Android intent or iOS copy | None |
| Return result | [Done] [It failed] [Later] | None |
| Cycle statement upload | Evidence for T_k | None |
| Award detail | Gross amount, date, state, tax caveat | B and C only (A sees its payment after T_3; C also sees the starter) |
| Withdrawal reply and high-water explainer | "This is what it's for" | Explainer copy for B and C. *Proposed:* A gets the reply without match wording |
| Lessons | 8–12 reviewed 2-minute lessons, English and Hinglish, plus growth lessons | None |
| Grow your money hub | Entry to growth lessons, calculators and ready to grow | None for lessons and calculators |
| Calculators (inflation, compounding and SIP, goal by date) | On-device arithmetic with user-entered rates and illustration labels | None |
| Ready-to-grow checklist | Unlocks after a 1-month buffer; four-item checklist | Held back for research participants until after T_3 (all arms alike) |
| Hand-off | "Choose a SEBI-registered platform yourself"; no links or names | As above |
| Coach | Scripted flows, fixed buttons | None |
| Settings | Notifications, language, consents, download, deletion, support, recovery, account change | None |
| Recovery web form | New-number recovery | None |
| Dispute and support | In-app tickets | None |
| Portal (two roles, MFA) | Programme owner: suppressed totals. Payroll approver: beneficiaries, files, status | Award lines can reveal arm to payroll (disclosed) |
| Ops console | Review queue, ledger, eligibility, support lookup, recovery checklist | Arm labels hidden from reviewers |

## UX and copy principles

- **No loss alerts, guilt or nagging.** Skip is a normal button. Copy is checked against the 2023 dark-patterns guidelines **[assumption — verify]** at G-L1.
- **A few seconds a month:** one payday tap, one statement upload.
- **Lock-screen privacy:** no amounts, names or goal names in notifications; push and email text stay generic.
- **Goal names stay with the user.** Never shared with the employer, never in analytics or reports, never sent to any model. Employer reports show only suppressed counts of goals reached.
- **Save for every goal, with your employer adding to it.** The emergency buffer is the sensible first goal, offered as a suggestion, never a requirement. Don't call the product an emergency-fund coach.
- **Spending on a goal is success.** Celebrate it; never question it; never suggest a match is at risk.
- **Never imply the employer pays for a purchase.** The match is on saving across the whole account, not on any goal.
- **At most 3 nudges a week, with quiet hours.** Quiet hours: times to be decided.
- **Habit streak.** *Proposed (not yet decided; product founder):* a monthly, self-reported habit streak updated on [Done], with one flex month every six months and no daily streaks. It is never shown as verified saving; the verified contribution metric lives in analytics only.
- **Anti-phishing copy, word for word:** "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." We never call. Repeated in Settings and on recovery and support screens.
- **Withdrawals are never questioned or classified.** No metric or prompt asks why money was taken out.
- **Goal timelines are quiet.** "On track", "behind" or "ahead" appear only inside the app, never as an alert or notification, and "behind" never carries loss or guilt language.
- **Growth copy rules:** never "you should invest" or "best fund"; no return promises; "Past returns don't guarantee future returns" wherever returns appear; "Check the platform is SEBI-registered" on every hand-off; example rates are labelled "Illustration only, not a forecast"; never name, rank or link any fund, bank, platform or scheme, and never recommend an allocation.
- **Teach, give tools, hand off.** "Save for every goal, then learn to grow it, with your employer adding to your savings." The help is conflict-free because we earn nothing from any platform.
- **Gross, not net,** unless payroll supplies the net figure.
- **Coach tone:** a calm older sibling; one idea and one button per message; lakh and crore; English or Hinglish.
- **Education, not advice:** never name a bank, fund or scheme.
- **Say who owes what:** us for calculation, payroll for payment, the bank for UPI.

## Open decisions

1. **Account-change line policy** (3b): G-L2 and G-L3.
2. **Identity trust boundaries**, meaning eligibility codes or file, the name source and beneficiary disclosure (journeys 1 and 5a): G-L3 and the contract.
3. **Research withdrawal rule and when arm A's payment becomes due** (3e): the ethics committee and G-L3.
4. **Deletion while award lines are outstanding** (3e): G-L3.
5. **Beneficiary set-up timing** for all randomised participants, in time for arm C's first-payroll starter (5a): payroll dry runs and the contract.
6. **Habit streak rules and quiet-hour times:** product founder, with counsel copy review.
7. **Baseline review time** of up to 1 business day: product founder.
8. **Any HR need for an enrolment list:** G-L3 and the contract (default: none).
9. **Goal allocation rules:** default split, whether the split may exceed the last verified balance, and the neutral prompt when the verified total falls below it (G1): product founder.
10. **Goal data in deletion and data download** (goal names are personal data): G-L3.
11. **Whether the coach may suggest an order across the user's own goals** (amber in the matrix): G-L1.
12. **Growth content, calculators and hand-off outside SEBI adviser and research-analyst rules**, including whether labelled example rates and the goal-by-date amount (both amber) may be shown: G-L1.
13. **What counts as "1-month buffer exists"** for the ready-to-grow unlock (GR3): product founder.
14. **Calculator inputs kept on the device only** (GR2): G-L3.
15. **Ready-to-grow hold-back until after T_3** for research participants: statistician at G-S, disclosed in the registration.
16. **How "on track" is worked out** (the saving window and the minimum history, G1): product founder.
17. **AA balances instead of statement uploads** for consenting pilot users: decided, yes, if the G-V conditions are met (partner contracted, counsel and the statistician agree, AA passes the evidence test). The baseline and cycle statement steps in journeys 1 and 2 then gain an AA consent path, still to be designed; statement upload stays as the fallback.
18. **Phase 4 scope and journeys:** after a Phase 3 Go, subject to the Phase 4 gates (see [09-vision-and-platform.md](09-vision-and-platform.md)).
