# Finance 101: MVP feature specification

Purpose: define every MVP feature by surface, with its behaviour and testable acceptance criteria, plus the coaching limits, copy rules, scope boundaries and the deferred roadmap.

Source: plan v3 multi-goal, growing-money and all-in-one vision amendments (2026-12-21), §3 (MVP spec, items 8, 8a, 8b), §2a (money flow and states), §2b (verification and reward basis), §2c (SEBI coaching matrix), §2d (privacy, payroll files, recovery), §2f (eligibility, arms, allocation); exploration summary §1, §2, §4, §8.

---

## 1. How to read this spec

- Features are numbered by surface: **E** for the employee app, **P** for the employer portal, **O** for the ops console.
- Each feature has a **purpose**, its **behaviour**, and **acceptance criteria (AC)**. Phase 1 exits only when the plan v3 §3 flows pass acceptance testing with fake data (plan v3 §1).
- Detail plan v3 does not decide is labelled **Proposed (not yet decided)**.
- All copy is subject to counsel sign-off and the G-L1 locked copy library (plan v3 §2c).
- Journeys: [03-user-journeys.md](03-user-journeys.md). Components: [04-architecture.md](04-architecture.md).

## 2. Feature map

```mermaid
flowchart TB
  subgraph App["Employee app"]
    E1["E1 Invite and sign-up"]
    E2["E2 Goal jars: create, timeline, allocate, reach, archive"]
    E3["E3 Nominate an account"]
    E4["E4 Baseline check and arm reveal"]
    E5["E5 Payday nudge"]
    E6["E6 Cycle statement check"]
    E7["E7 Progress and streak"]
    E8["E8 Lessons and scripted coach"]
    E9["E9 Settings, privacy and recovery"]
  end
  subgraph Grow["Grow your money, in the employee app"]
    GL["G-Learn growth lessons"]
    GC["G-Calc on-device calculators"]
    GR["G-Ready ready-to-grow checklist"]
  end
  subgraph Portal["Employer portal"]
    P1["P1 Access, MFA and two roles"]
    P2["P2 Beneficiary set-up and deactivation"]
    P3["P3 Payroll file and status upload"]
    P4["P4 Suppressed totals report"]
  end
  subgraph Ops["Ops console"]
    O1["O1 Verification queue"]
    O2["O2 Ledger and state view"]
    O3["O3 Eligibility"]
    O4["O4 Support lookup and disputes"]
    O5["O5 Recovery checklist"]
    O6["O6 Access logging"]
  end
  E1 --> E2 --> E3 --> E4 --> E5
  E5 --> E6
  E6 --> O1
  O1 --> O2
  O2 --> P3
  P3 --> O2
  E3 --> P2
  O2 --> E7
  E2 --> E7
  E2 -->|"Goals-reached counts, suppressed"| P4
  O2 --> P4
  O3 --> E1
  E8 --> GL
  GL --> GC
  E7 -->|"Unlocks after a 1-month buffer"| GR
  GC --> GR
  GR -->|"User chooses a regulated platform alone"| Ext["Outside Finance 101, no link"]
  E9 --> O5
```

## 3. Employee app

### E1. Invite and sign-up

**Purpose.** Let an invited employee join, prove eligibility and give separate consents before anything is shared.

**Behaviour** (plan v3 §3 item 1, §2f):
- Entry by an employer link and code from a generic HR invite.
- Phone login with an auto-filled login code.
- An 18+ check and a work-email check.
- Self-attested total experience of 3 years or less; tenure is HR-verified.
- **Eligibility source.** Proposed (not yet decided; G-L3 and the contract decide): the employer issues a per-person signed eligibility token (a single-use invite code) from its HR system, or uploads a minimal file of employee ID, work-email hash, legal name and a tenure-eligible flag. Either way the record carries provenance, an expiry, a leaver update and a retention rule. No full staff list ever reaches us. Leavers are notified by employee ID.
- Onboarding is resumable. Proposed (not yet decided): baseline review may take up to 1 business day, and the user is told so.
- A layered notice, then **four separate consents**: terms, sponsorship sharing, research, notifications.
- A "What your employer sees and never sees" screen before enrolment.
- Ineligible invitees get a polite decline and can join the consumer waiting list. No free app in the MVP.

**Acceptance criteria:**
1. A user without a valid, unexpired employer link and code (or eligibility token) cannot create an account, and each token works once.
2. A user who declares an age under 18 cannot proceed.
3. Each of the four consents is a separate, unticked control. Declining the research or sponsorship-sharing consent blocks enrolment in the pilot but not reading the notice.
4. The "What your employer sees and never sees" screen is shown, and acknowledged, before the enrol action is enabled.
5. A user who fails eligibility sees the decline screen with a waiting-list option, and no enrolment record or award line is created.
6. Every consent grant and change produces an audit-log event (plan v3 §2d).

### E2. Goal jars

**Purpose.** Let the user save for every goal they have, in one nominated account, with the emergency buffer suggested first.

**Model.** One nominated account, many goal jars. Jars are labels in the app; the user allocates the account's balance across them. The allocation is user-declared and never verified. There is still one bank statement a month per participant. The match is paid on total account growth above H, never per goal (plan v3 multi-goal amendment, §2b, §3 item 2).

Proposed data model (not yet decided; settled in [04-architecture.md](04-architecture.md)):
- `Goal`: participant, name, type (emergency or custom), target, optional date, status (active, reached or archived), timestamps;
- `GoalAllocation`: user-declared amounts per goal;
- the existing account-level AB and H, plus `programme_year` on H.

Goal names are free text written by the user. They are personal data: kept out of analytics, never sent to the employer and never sent to any model.

**Payday and plan amount** (plan v3 §3 item 2 as amended 2026-12-21):
- **Payday is the employer's payroll date (P_k)**, fixed per employer at onboarding from the programme's pay calendar (P_k, C_k). The user can't change it. It alone drives T_k, evidence deadlines, files and research windows.
- The user picks their plan amount from presets, and may set a **reminder preference** (day and time). That is only a reminder setting, never a payday.

#### E2a. Create a goal

**Behaviour.**
- An **Emergency jar** is created by default. Its essential costs come from presets, and targets for 1 and 3 months are worked out on the device. The user can rename it.
- The user can add any number of other **cash savings goals**, each with a name, a target amount and an optional date (for example a phone, fees, travel, a festival or a wedding). No photo.
- The coach suggests a 1-month buffer before other goals ("many people build a 1-month buffer first"). It's a suggestion: users can create any goals in any order.
- Investment, insurance and loan goals are not allowed (red in the matrix, §6).

**Acceptance criteria:**
1. A new participant has exactly one Emergency jar after onboarding, which they can rename but not convert into a non-cash goal.
2. The Emergency jar's 1-month and 3-month targets equal 1× and 3× the sum of the selected essential-cost presets, calculated on the device.
3. A custom goal can be created with a name and target, with or without a date, at any time, whether or not the Emergency jar has reached any target.
4. No image upload control exists anywhere in the flow.
5. Goal-type presets and copy offer only cash savings goals; no screen offers, names or links an investment, insurance or loan product for a goal.
6. Goal names never appear in analytics events, push payloads, employer reports, support exports or any model input.

#### E2e. Goal timeline and on-track view (MVP)

**Behaviour** (plan v3 §3 item 2, all-in-one vision amendment). Each goal may have an optional target date. A goal with a date shows "on track", "behind" or "ahead", worked out from the user's own recent saving. This is arithmetic on the user's own inputs, so it is green in the matrix. It shows in the app only, never as an alert. The cross-account version of this view is Phase 4 (§9).

Proposed (not yet decided; product founder decides before build): "recent saving" is the average positive ΔAB over the last 3 accepted cutoffs, or fewer if fewer exist; the goal's share is the user's own allocation pattern; "on track" means that pace reaches the remaining target by the date, with a small tolerance band for "ahead" and "behind".

**Acceptance criteria:**
1. A goal without a target date shows no status. A goal with one shows exactly one of "on track", "behind" or "ahead".
2. The status is computed only from the user's own recent saving and their own target, date and allocation; it never uses salary, other users' data or an app-proposed amount.
3. The status appears in the app only. No push, SMS, email, badge or lock-screen message is ever triggered by it, including when a goal moves to "behind".
4. "Behind" copy is neutral and offers the user's own options (move the date, change the target, or keep going), with no guilt or urgency framing.
5. The status never affects the match, H, award lines or the research outcome.
6. Until the first accepted cutoff after the goal was created, the view shows "not enough saving yet to tell" instead of a status. Proposed (not yet decided).

#### E2b. Allocate the balance

**Behaviour.**
- The user splits the account's latest evidenced balance across jars by tapping presets or entering amounts. Money not given to a jar is shown as "unallocated".
- Allocation is the user's own label. It is never checked against the statement and never changes the match.
- The plan amount is chosen from presets; the user may say which jar each payday move is for.

**Acceptance criteria:**
1. The sum of allocations plus "unallocated" always equals the latest evidenced account balance shown in the app.
2. If a new statement shows a lower balance than the current allocations, the app asks the user to re-allocate and shows the shortfall as negative unallocated; it never questions why. Proposed (not yet decided): the app pre-fills a suggestion that takes the shortfall from the most recently reached or least-funded jar.
3. Changing an allocation never creates, changes or reverses an award line.
4. The plan amount can be chosen without typing, and the app never proposes an amount derived from salary (amber in the matrix) unless counsel approves it at G-L1.
5. The payday shown is read-only and comes from the employer's pay calendar. Changing the reminder preference never changes P_k, T_k or any deadline.

#### E2c. Reach a goal

**Behaviour.** When the user spends a goal's money on its purpose (buying the phone, paying the fees), they mark the goal as reached. The app celebrates it as a completed goal. This is user-declared and never questioned.

**Acceptance criteria:**
1. "Mark as reached" is available on any jar at any time, including before the target is met, and asks for no reason or proof.
2. Reaching a goal shows a celebration and moves the jar to `reached`.
3. Reaching a goal never claws back, reverses or holds a match already earned, and never changes H.
4. The app explains plainly that new saving earns the match once the account passes its previous high, and that H resets at the next programme-year renewal (plan v3 §2b).

#### E2d. Archive a goal

**Behaviour.** The user can archive a goal they no longer want, reached or not. Any amount still allocated to it returns to "unallocated".

**Acceptance criteria:**
1. Archiving moves the jar to `archived`, returns its allocation to "unallocated", and keeps its history visible in an archived list.
2. The Emergency jar can be archived only after the user confirms once; it is never deleted, and the coach doesn't nag to restore it. Proposed (not yet decided).
3. Archiving never affects any award line, H or the research outcome.
4. Deleting the account erases goal names with the rest of the account data (E9).

### E3. Nominate an account

**Purpose.** Bind the user's goal jars to one account the user owns, so awards land correctly and evidence can be checked.

**Behaviour** (plan v3 §2a, §2b, §2d):
- A savings account in the user's own name, not the salary account, checked by in-house name match against the statement. A penny-drop or verification vendor is used only if G-L3 approves it **[assumption — verify]**.
- **Name source.** Proposed (not yet decided; G-L3 and the contract decide): the legal name comes from the employer's minimal eligibility record. The holder name on the bank-generated statement must match it after normalisation (case, initials, spacing, salutations). A mismatch goes to manual review with a documented reason. A self-entered name is never enough.
- **Destination binding.** Where the user's UPI app supports paying to account number and IFSC **[assumption — verify]**, the UPI destination is built from the verified account details. A VPA the user enters is accepted only if the G-V harness has shown a binding method that proves payments *to* the VPA land in the nominated account.
- One participant per account (keyed hash of account number and IFSC). A change restarts verification with a 7-day hold and notice to the old device and email.
- **Account-change payment policy.** Proposed (not yet decided; G-L2 and G-L3 decide):

| Line state at the change | Handling |
|---|---|
| Not yet in a file (`computed`, `held`, `awarded`) | Held until the new account is verified, then paid to the new account |
| `in_file` or `approved`, not yet initiated | Payroll is asked to pull them; pulled lines are `superseded` and re-issued to the new account. If payroll can't pull them, they go to the old verified account, unless the change is flagged as possible takeover (raised through recovery or reported by the user), in which case payroll must pull them |
| `transfer_initiated` or `pending` | Complete to the old account; they can't be recalled |
| Returned transfers | Move to `failed_retry_due` and are retried to the new account once it is verified |

The recovery rule that payouts keep going to the verified account (E9) covers device or number recovery only, never account changes.

**Acceptance criteria:**
1. A second participant nominating an account whose keyed hash already exists is rejected, across all employers.
2. A name mismatch against the employer's legal-name record blocks automatic acceptance and routes to manual review with a recorded reason; the user can't override it.
3. A test credit *from* a VPA is never accepted as binding proof.
4. After an account or VPA change, the app shows the 7-day hold, notices go to the old device and email, and each open line is handled per the policy table above.
5. Under P-Bank, the account details reach the employer only once per account, at beneficiary set-up (P2).

### E4. Baseline check, randomisation and arm reveal

**Purpose.** Capture the starting balance on evidence, then assign the arm without anyone predicting or choosing it.

**Behaviour** (plan v3 §3 item 4, §2f):
- The user uploads a bank-generated statement covering the onboarding date (evidence standard as in E6).
- After acceptance, the app reveals the arm from the statistician's pre-generated blocks, stratified by employer and 4 pay bands, at A:B:C = 2:2:1.
- The app then shows the plan screen for the user's arm, and the first save is the last onboarding step.

**Acceptance criteria:**
1. No arm is revealed, and no allocation is consumed, before baseline evidence is in an accepted state.
2. Every reveal writes an audit-log event (plan v3 §2d "allocation reveals").
3. The allocation sequence is not readable by staff, reviewers or the app before reveal (concealed allocation, plan v3 Phase 1 work package).
4. Enrolment opens only within the 14-day window starting the day after a payday.
5. The plan screen copy differs by arm and states the arm's terms exactly as in the registered consent, including the research-withdrawal condition and that leavers are paid in final settlement.
6. Participation-payment eligibility is a per-arm configuration, not hard-coded. The default is arm A only, pending G-S and final registration; the alternative is all arms (employer budget at 250 enrolled: ₹3.5 lakh or ₹5.0 lakh, plus on-cost).

### E5. Payday nudge

**Purpose.** Turn payday into a few-second habit: one prompt, one tap, the move made in the user's own UPI app.

**Behaviour** (plan v3 §3 item 5):
- A local notification on the employer payday (P_k), at the user's reminder preference time if set. The lock-screen text says "It's payday" and shows no amount.
- Choices: **[Move ₹X]**, **[Half]**, **[Skip]**.
- On Android the app opens the UPI app with the bound destination. On iOS it shows details to copy.
- On return: **[Done]**, **[It failed]**, **[Later]**.
- The app never pulls or holds money, or sees a bank or UPI PIN or OTP (plan v3 §2a).

**Acceptance criteria:**
1. No amount, employer name, balance or goal name appears in the notification payload or lock-screen text.
2. Skip is always available and is never followed by a guilt message or a second prompt the same day.
3. On Android, the UPI hand-off pre-fills the verified destination; the user cannot edit it into a different payee inside our app.
4. Self-reported Done never creates an award line. Awards come only from accepted evidence (E6, O1).

### E6. Cycle statement check

**Purpose.** Collect the evidence for the award and the research outcome.

**Behaviour** (plan v3 §3 item 6, §2a, §2b):
- After each cutoff T_k (payday + 7 days), the app asks for a guided statement upload. Evidence is due by T_k + 5. Late evidence is accepted until T_{k+1}; its award is paid a cycle later and flagged.
- **Evidence standard:** a bank-generated statement, preferably a downloaded PDF, showing a masked account number matching the nominated account, the holder's name, a date range covering the cutoff, the closing balance and the transactions. Single-line crops are rejected.
- Metadata is stripped on upload.
- At T_3, the app requests one statement running from baseline to T_3. T_3 evidence is accepted until T_3 + 14.
- Arms B and C then see the gross award and its pay date. Expected net is shown only when payroll supplies it; otherwise: "Tax is deducted as your payroll applies it".

**Acceptance criteria:**
1. Uploaded files are stored with per-object encryption in India and are never downloadable by reviewers (plan v3 §2d).
2. The award screen shows "₹X from your employer, before tax" and never a computed net figure unless payroll supplied it.
3. Late submissions after T_k + 5 and before T_{k+1} are accepted and flagged; after T_{k+1} the cycle earns nothing and growth is measured at the next cutoff against the last H.
4. Participants not eligible for the match (arm A) see no match figure. Participants eligible for the participation payment under the per-arm configuration (default arm A only) see its terms: ₹1,000 in the first P-Bank run after T_3, conditional on not having withdrawn from the research, and paid in final settlement if they leave.

### E7. Progress and streak

**Purpose.** Reward consistency and treat a withdrawal, whether an emergency or a goal reached, as savings doing their job.

**Behaviour** (plan v3 §3 item 7):
- Total account growth, each jar's progress towards its target and date (from the user's allocation), Emergency jar milestones at 1 and 3 months of essential costs, and a list of goals reached.
- A **monthly payday streak** with one flex month every six months and no loss alerts. Proposed (not yet decided; product founder decides before build): this is a self-reported *habit streak*, updated on the "Done" tap. It is separate from the *verified contribution* metric (analytics only, updated on accepted evidence showing positive ΔAB; see [01-product-overview.md](01-product-overview.md)).
- A withdrawal gets "This is what it's for". The app explains plainly that money put back after a withdrawal isn't matched again until the account passes its previous high, and that H resets at each programme-year renewal.

**Acceptance criteria:**
1. Balances shown come from accepted evidence, not self-reports, and are labelled with the statement date.
2. No notification or screen warns of losing a streak.
3. A missed month consumes the flex month automatically if one is available. The habit streak is never labelled "verified" and never feeds the award or the verified-contribution metric.
4. The withdrawal message appears whenever accepted evidence shows AB below H, with the high-water explanation.
5. Earned awards are never shown as reversed because of a withdrawal.

### E8. Lessons and scripted coach

**Purpose.** Teach the basics at the right moment, and coach without ever giving advice.

**Behaviour** (plan v3 §3 item 8, §2c):
- 8–12 reviewed 2-minute lessons, in English and Hinglish, plus the growth lessons (G-Learn). Each is factual, reviewed and dated.
- The coach (plan v3 §3 item 8b) is scripted flows with fixed buttons. No free text reaches any model.
- At most 3 nudges a week, respecting quiet hours.
- A scripted goal flow helps the user name goals and set targets. It suggests a 1-month emergency buffer first (green: "many people build a 1-month buffer first"), but never blocks other goals. Suggesting an order across the user's own goals from their inputs is amber and needs G-L1 approval.
- Off-script questions get the fixed reply: "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees".

**Acceptance criteria:**
1. No free-text input in the coach is sent to any language model or third party.
2. A rate limiter blocks a fourth proactive nudge in any rolling 7-day window, and no nudge is sent in quiet hours (quiet hours: times to be decided).
3. Every lesson displays its review date, and only lessons with counsel sign-off are published.
4. No lesson, button or reply names a bank, fund, scheme or insurer.

### E9. Settings, privacy and recovery

**Purpose.** Give the user control over their data and a safe way back in.

**Behaviour** (plan v3 §3 item 9, §2d):
- Notifications, language, consent withdrawal, data download, deletion, support and recovery.
- A permanent note: "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password."
- The account continues free after the user leaves the employer.
- Recovery follows plan v3 §2d: a lost device on the same number gets 72 hours read-only and a 7-day freeze on account and VPA changes; a new number needs the old device, or a web form with an email code and a fresh statement. During device or number recovery, payouts keep going to the verified account. This rule does not govern account changes (E3).
- **Research withdrawal.** Proposed default (not yet decided; the ethics committee and G-L3 decide, and it remains uncertain):
  - withdrawal stops all future research collection and use;
  - data already collected stays in the pseudonymised research set only if the consent said so and the ethics committee approves; otherwise it is deleted and the linking key destroyed;
  - the participation payment becomes due at T_3 to eligible participants still randomised and not withdrawn on that date; someone who withdraws before T_3 is not paid it;
  - leaving the employer is not withdrawal: a leaver who hasn't withdrawn is paid any participation payment due, and all earned awards, in final settlement.
  The consent copy, the award state model, support scripts and retention jobs all use this same rule.

**Acceptance criteria:**
1. Withdrawing research consent stops future research collection and use, keeps every earned award, and applies the participation-payment rule above.
2. A deletion request erases account data within 30 days; audit and research records follow the retention rules in [05-security-privacy.md](05-security-privacy.md).
3. The anti-phishing note is visible on the settings and support screens at all times.
4. During the 72-hour read-only period, no setting, account or VPA change is possible.

## 3a. Grow your money (G-Learn, G-Calc, G-Ready)

Source: plan v3 growing-money amendment (2026-12-21), §2c "Growing money" row, §3 item 8a. The principle: teach, give tools and hand off; never advise or sell. All three ship in the MVP. Details below the plan's decisions are Proposed (not yet decided). G-L1 must confirm all of it stays outside SEBI's investment-adviser and research-analyst rules **[assumption — verify]**.

**Shared rules for all three:**
- No product, fund, bank or platform is named, ranked, linked or referred to. No commissions (the covenant is unchanged).
- Money moved out of the nominated account to invest is an ordinary withdrawal: never questioned, no clawback, earns nothing. No ledger rule changes.
- We never track holdings held elsewhere.
- **Pilot hold-back.** Every arm gets G-Learn and G-Calc equally. G-Ready prompts stay off for research participants until after T_3. The registration discloses this; the statistician confirms it at G-S.
- **Analytics** (Proposed): `growth_lesson_completed`, `calculator_used` (calculator type only) and `ready_to_grow_unlocked` / `ready_to_grow_viewed`, with no amounts or rates. In the pilot, these are exploratory outcomes only.

### G-Learn. Growth lessons

**Purpose.** Teach how money grows, factually and without selling.

**Behaviour.** Short reviewed lessons on inflation, interest, compounding, FDs and RDs, mutual funds and SIPs, risk and time horizon, and how to check that a platform or adviser is SEBI-registered. English and Hinglish, like other lessons. Available to every user and every arm.

**Acceptance criteria:**
1. Every growth lesson shows its review date and is published only with counsel sign-off.
2. No lesson names or ranks any fund, bank, platform or scheme, or links to one; generic category explainers only (green in the matrix).
3. Any lesson that shows returns carries "past returns don't guarantee future returns".
4. The SEBI-registration lesson explains how to check registration and ends with "check the platform is SEBI-registered", without naming any platform.
5. In the pilot, all arms see the same lessons at the same times.

### G-Calc. On-device calculators

**Purpose.** Let users see what inflation, compounding and time do to their own numbers.

**Behaviour.** Three calculators, worked out on the device:
- what inflation does to a sum;
- compounding and SIP growth;
- how much a goal needs by its date.

The user enters the rates. Any example rate is labelled as an illustration, not a forecast (amber in the matrix, so it needs G-L1 approval).

**Acceptance criteria:**
1. Every calculation runs on the device. Proposed (not yet decided): calculator inputs and results are never sent to our servers.
2. Rate fields start empty, or with an example rate labelled "Illustration, not a forecast" if G-L1 approves example rates.
3. Results never name a product and never say "you should invest" or "you will earn".
4. Where a result shows growth from returns, the screen carries "past returns don't guarantee future returns".
5. `calculator_used` analytics carries the calculator type only, never inputs, rates or results.
6. The goal-date calculator can read a goal's target and date from E2 on the device, but never sends the goal name anywhere.

### G-Ready. Ready-to-grow checklist and hand-off

**Purpose.** Hand a user who is ready over to investing on their own terms, safely and conflict-free.

**Behaviour.**
- **Unlock** (Proposed, not yet decided; the product founder and G-L1 decide): G-Ready unlocks when the latest verified account adjusted balance (AB at the last accepted cutoff) covers 1 month of the Emergency jar's essential costs. It never depends on the user's unverified jar split.
- **Checklist:** buffer in place; goals funded; risk understood; choose a regulated platform yourself.
- **Hand-off:** the last step explains how to check SEBI registration and tells the user to choose a SEBI-registered platform or adviser of their own choice. The app has no link, no referral and no named platform. The user invests outside Finance 101.

**Acceptance criteria:**
1. G-Ready stays locked until AB at the last accepted cutoff is at least 1× the Emergency jar's monthly essential costs. Changing jar allocations never locks or unlocks it.
2. If a later accepted cutoff shows AB below that level, G-Ready shows the checklist's "buffer in place" step as not met, without any alert. Proposed (not yet decided).
3. For research participants, G-Ready prompts and the unlock stay off until after T_3, in every arm.
4. No screen in the flow contains a URL, deep link, platform name or logo, or any referral code.
5. The flow never suggests an allocation or ranks options (red in the matrix). Proposed (not yet decided): it never suggests how much to invest; that is amber and needs G-L1 approval.
6. Ticking "risk understood" requires completing the risk-and-time-horizon lesson first.
7. If the user later withdraws money to invest, the app treats it like any withdrawal ("This is what it's for"); no prompt asks where the money went.

## 4. Employer portal

The portal is server-rendered, with MFA and two roles (plan v3 §3, §4).

### P1. Access, MFA and two roles

**Behaviour.** One access statement, used across all docs:
- **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
- **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus a one-time account number and IFSC at beneficiary set-up.
- **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.

**Acceptance criteria:**
1. Login requires MFA for every user.
2. The Programme owner cannot see any individual record, name list, enrolment list or award line.
3. The Payroll approver sees only what payroll needs: employee ID, name, cycle, award type, gross amount and beneficiary reference, plus account details during beneficiary set-up only.
4. Each employer receives a monthly report of its own portal access (plan v3 §2d).

### P2. Beneficiary set-up and deactivation tasks

**Purpose.** Let employer finance add each participant's account once, safely, and remove it when no longer needed.

**Behaviour** (plan v3 §2d): the portal shows the name, account number, IFSC and employee ID once, never by email. The employer adds the beneficiary in its bank portal and confirms. It deactivates the beneficiary within 30 days of programme exit or an account change, and confirms.

Proposed (not yet decided; G-L3 and the contract decide): account details appear only inside an MFA-authenticated payroll session, after step-up authentication. They are shown once, expire after 48 hours, never appear in URL parameters, are never cached (no-store), and every view is audit-logged.

**Acceptance criteria:**
1. Account details are shown once per participant per set-up, only after step-up authentication in a payroll session, and never included in monthly files or URLs.
2. Each task has a confirm action; unconfirmed tasks surface as overdue.
3. Deactivation tasks are raised automatically on exit or account change.

### P3. Payroll file and status upload

**Purpose.** Hand payroll an approvable file each cycle and take back what happened.

**Behaviour** (plan v3 §2a, §2d): an on-demand, watermarked file, never emailed. Under P-Bank, lines carry beneficiary references and a fixed narration of programme code and cycle. The approver uploads the status file, which we parse, reconcile and delete.

**Acceptance criteria:**
1. A file link fails after 48 hours or after one use per approver.
2. No account number appears in any monthly file.
3. A reconciliation gap blocks generation of the next file (plan v3 §2a invariants). Success means all states reconciled and the next file unblocked, not that every line is credited: `pending`, `failed_retry_due` and `alt_account_required` lines can reconcile correctly.
4. The uploaded status file is deleted after parsing.
5. The deletion confirmation is required before the next approval.

### P4. Suppressed totals report

**Behaviour.** A fixed report schema, defined before build (plan v3 §2d, §2f; final controls are a G-L3 requirement):
- fixed cohorts (enrolment wave) and monthly time buckets;
- counts only; no rupee totals per employer below programme level, and the programme-level award total shown only to the payroll approver;
- goals reached may be shown as a suppressed count only; never goal names, and never goal types per person;
- a minimum cell of 25 plus complementary suppression;
- no ad-hoc filters and no overlapping cuts;
- month-on-month differencing protection: a change smaller than 25 between periods is suppressed, or the series is reported with a lag;
- pay-band results pooled across employers.

**Acceptance criteria:**
1. Automated derivability tests in CI show that no cell under 25 can be derived by subtraction, within a report or across consecutive months.
2. The portal offers no filter, cut or export beyond the fixed schema.
3. The Programme owner never sees rupee totals; reports never show balances, transactions, withdrawals or app usage.
4. In Phase 2, reports are produced manually as PDFs from the same schema and suppression rules (plan v3 §3).

## 5. Ops console

All ops actions are access-logged (plan v3 §3).

### O1. Verification queue

**Purpose.** Review evidence accurately, blind to arm, with fraud controls.

**Behaviour** (plan v3 §2b): no-download viewer with watermarks; counterparty masking where the format allows; counterparty names never extracted. Reviewers don't see arm labels. Global duplicate detection by file hash, image fingerprint and keyed hashes of transaction references. A second reviewer checks flagged items. Seeded submissions with known ground truth enter monthly in Phase 2.

**Acceptance criteria:**
1. The arm label is not visible anywhere in the reviewer's view.
2. A duplicate file or transaction reference across any user or employer is flagged before acceptance.
3. Flagged items cannot be accepted without a second reviewer.
4. Review minutes are recorded per item.

### O2. Ledger and state view

**Purpose.** Compute awards and track every line to a terminal state.

**Behaviour.** The high-water engine (plan v3 §2b) and the current-state model with exactly the award states in plan v3 §2a, from `computed` to the terminal states such as `credited`. Entries are append-only and signed; the current state shown is a projection derived from them, not an edited field. Detail: [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

**Acceptance criteria:**
1. The engine reproduces every plan v3 §2b worked example exactly.
2. At most one line per employee, cycle and award type.
3. Corrections post a negative entry and a new referencing line; no line is ever edited.
4. `lapsed` is unreachable unless G-L2 permits it for that award type.

### O3. Eligibility

**Purpose.** Apply HR-verified tenure and the self-attestation consistently. **AC:** eligibility decisions record their basis; leavers stop earning for cycles closing after their last working day.

### O4. Support lookup and disputes

**Purpose.** Answer questions and disputes in-app. **AC:** disputes are answered within 5 business days; support never requests the login code or any bank or UPI OTP, PIN or password; support scripts apply the research-withdrawal rule in E9; support tickets never contain evidence images (plan v3 §2a, §2d).

### O5. Recovery checklist

**Purpose.** Restore access safely. **AC:** recovery is run from a scripted checklist, never by phone, and each step is logged (plan v3 §2d).

### O6. Access logging

**Purpose.** Make every sensitive action traceable. **AC:** every event in the plan v3 §2d audit-log list is written with no direct identifiers to write-once storage in India.

## 6. SEBI coaching matrix

All coach scripts, lessons and support replies follow this draft matrix, which G-L1 must settle (plan v3 §2c). Whether goal-based savings coaching that touches no securities falls outside SEBI's adviser rules is itself **[assumption — verify]**. In the MVP only **green** items ship; amber items need counsel approval first; red items are never built.

| Use case | Green | Amber | Red |
|---|---|---|---|
| Fund target | Arithmetic on costs the user picks; "guides often suggest 3–6 months" | A target based on the user's situation | Any product link |
| Goal types | Any user-named cash savings goal (phone, fees, travel, festival, wedding); "many people build a 1-month buffer first" | Suggesting an order across the user's own goals from their inputs | Investment, insurance or loan goals; any product or scheme named for a goal |
| Payday amount | The user's own amount, half of it, or skip | An amount the app proposes from salary | Splitting money across products |
| Where to keep it | "A savings account in your name you can use any time" | A neutral explainer of account categories | Naming a bank, fund or scheme |
| Lessons | Factual, reviewed and dated | Explaining the tax regimes | Tax-saving product picks or insurance |
| Investment display (vision amendment) | From Phase 4 only: a read-only view of the user's own holdings from AA data, with factual labels | Summaries such as "x% of your investments are in equity" | Naming, ranking or recommending a holding, fund or platform; buy or sell suggestions |
| Wellness score (vision amendment) | A published formula; generic ways to raise it (build cover, cut high-cost debt, fund goals) | Weighting the score from the user's own risk data | Calling it a credit score; any product recommendation tied to the score |
| Growing money (growth amendment) | Factual lessons on inflation, interest, compounding, FDs, RDs, mutual funds and SIPs; calculators that use the rates the user enters; generic category explainers; "use a SEBI-registered platform or adviser of your choice" and how to check registration | Example return rates shown as labelled illustrations; suggesting how much to invest based on the user's own data | Naming or ranking any fund, bank, platform or scheme; recommending an allocation; links, referrals or commissions; tracking external investments before Phase 4 (see the Investment display row) |
| Off-script questions | "We don't advise on investments, loans or insurance. A SEBI-registered adviser can. We don't refer you or earn fees" | Human support applying this matrix | Free-form AI or risk profiling |

If a red item is found live, it is removed within 24 hours (plan v3 §5, risk 8).

## 7. Notification and copy rules

**Notifications:** push and lock-screen text is generic, with no amounts, names or employer; SMS only for login codes; at most 3 proactive nudges a week; quiet hours (times to be decided); no WhatsApp (plan v3 §2d, §3).

**Growth copy rules** (growth brief; binding):
- Never "you should invest", "best fund" or any ranking.
- No return promises, and no "you will earn".
- Wherever returns appear: "past returns don't guarantee future returns".
- Wherever a platform or adviser is mentioned: "check the platform is SEBI-registered".
- Example rates are always labelled "Illustration, not a forecast".
- Proposed (not yet decided): growth notifications are generic ("A new lesson is ready"), count towards the 3-a-week limit, and never urge users to move their buffer.

**Goal notifications** (multi-goal brief; specifics Proposed, not yet decided):
- Never put a goal name, goal type, target or amount on the lock screen or in a push payload. "You reached a goal" is fine; "Phone fund: ₹12,000 reached" is not.
- Goal events (a target met, a date approaching) count towards the 3-a-week limit and respect quiet hours.
- No deadline pressure: no countdowns, no "only N days left", no alert when a goal falls behind its date.
- A goal reached is celebrated in the app only; there is no reminder to refill a reached or archived goal.
- The buffer-first suggestion appears at most once at goal creation and once in the coach flow, never as a repeated nudge.
- Analytics events for goals are `goal_created` (type only, never the name), `goal_reached` and `goal_archived`, with no amounts.

**Copy:**
- Promise the gross amount only (E6).
- No guilt, shame, urgency or loss framing; nudges are reviewed against the 2023 dark-patterns guidelines at G-L1 (plan v3 §2c).
- Withdrawals: "This is what it's for". Never ask why.
- Never use "verified" claims if G-V fails (plan v3 §1). Proposed (not yet decided): never describe savings or a jar as "locked".
- Anti-phishing, word for word everywhere: "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." We never call.
- Only claims on counsel's schedule of permitted claims may appear in marketing or the app (plan v3 §2c).
- Languages: English and Hinglish. A Hindi interface is out of scope.

## 8. Out of scope for the MVP

From plan v3 §3, unchanged:
- SMS reading, Account Aggregator, statement parsing and OCR.
- Goal photos and a safe-to-spend figure.
- Free-form AI and WhatsApp.
- Tiers, coins, vouchers and referrals.
- The "Ask my employer" button, public consumer sign-up, and a free app for ineligible invitees.
- HR system or payroll integrations; P-Slip and P-Provider in the efficacy build.
- Debt, gig-worker and family flows.
- A Hindi interface, voice and other markets.
- The unsponsored cohort.

## 9. Later roadmap (deferred features)

Each item stays deferred until its gate or evidence exists. None of these is scheduled. The overall sequencing is in [08-delivery-roadmap.md](08-delivery-roadmap.md).

| Feature | Why deferred | Gate or evidence that would unlock it |
|---|---|---|
| Statement PDF parsing, then bank digital-signature checks | Manual review is cheaper to build first | Phase 3 Go; the plan's automation path, targeted before about 25 employers (plan v3 §2b, §2e). Signature checks only where banks provide them **[assumption — verify]** |
| AA balances for pilot verification (decided 2026-12-21, conditional) | Data goes only to regulated entities **[assumption — verify]** | An AA partner contracted by G-V; counsel and the statistician agree; AA passes the G-V evidence test; consenting pilot users only, with statement upload as the fallback (plan v3 vision amendment item 7) |
| P-Provider payouts | Out of MVP | A Go result, an authorised provider, and G-L1 and G-L2 opinions on that route |
| P-Slip operational pilots | Cannot separate employer money from the employee's | Only if G-R fails for P-Bank, priced as operational, with no efficacy claims (plan v3 §2a) |
| Match carry-forward | Keeps employer cost predictable | Founder decision (plan v3 §2b) |
| Public consumer sign-up and free tier | Cost and focus | Employer revenue, retention and cost to serve known (exploration summary §8) |
| Paid consumer tier | Fallback, or an optional subscription from Phase 4 | Match model stopped and retention supports it (plan v3 Phase 3), or Phase 4 consumer-tier pricing (vision amendment) |
| "Ask my employer" button | Needs a consumer base | Public consumer launch |
| Status tiers (Shuru → Pakka → Surakshit → Azaad) | Out of MVP scope | Proposed (not yet decided): retention data from the pilot shows progress feedback matters |
| Save More Tomorrow pledge, optional goal locks | Not in MVP; locks must never block emergency access | Proposed (not yet decided): counsel review and evidence from pilot behaviour |
| Free-form AI coach | Advice boundary and cost | Proven advice controls and costs (exploration summary §8); counsel sign-off |
| Fee-only investment advice (Proposed, not decided) | Needs SEBI registration **[assumption — verify]**; outside the MVP's teach-tools-hand-off line | Exploratory only, after the pilot: a founder decision, SEBI registration and counsel advice, with fees paid by the user or employer and still no commissions (covenant unchanged) |
| WhatsApp reminders (opt-in only, no AI bot) | Platform bars general AI assistants (plan v3 §2g, S6) | Recheck WhatsApp terms before any use |
| Hindi interface and voice | Scope | Proposed (not yet decided): demand from pilot users |
| Gig-worker payout autopilot | Needs a gig platform and bank partner | A platform sponsor signed the same way as an employer (exploration summary §7) |
| Debt-to-buffer coaching | Sensitive data and advice risk | Counsel opinion on the advice boundary |
| HR and payroll integrations; other markets | Manual is fine at pilot scale; India first | Repeatable demand after Go (exploration summary §7) |

### 9.1 Phase 4: the all-in-one platform (Proposed)

The destination is an all-in-one personal-finance app; savings is the wedge. Phase 4 is built only after Phase 3 says Go, and has no fixed scope or budget yet. The full picture is in [09-vision-and-platform.md](09-vision-and-platform.md). Data comes through the AA network via a regulated partner, with the user's consent; no SMS reading and no screen scraping (plan v3 all-in-one vision amendment).

**Phase 4 gates, all required:** an AA partner contract and regulatory opinion; a DPIA for aggregated data; a security uplift (re-run the VAPT and review encryption scope); consumer-tier pricing; G-L1 sign-off on the investment display and the wellness score. If a gate fails, we stay on the wedge product (plan v3 risk 16).

| Phase 4 capability | What it is | Extra gate or condition beyond the Phase 4 gates |
|---|---|---|
| Aggregated bank balances | Every bank balance in one place, from consented AA data | AA partner contract; only regulated financial-information users receive AA data **[assumption — verify]** |
| Expense tracking | Categorised transactions from AA data | DPIA covers transaction data and third-party counterparty data |
| Read-only investments | The user's own holdings, with factual labels; no naming, ranking or recommending (matrix: Investment display row) | G-L1 confirms display isn't advice **[assumption — verify]** |
| Wellness score, 0 to 100 | Published formula; inputs: months of emergency cover, savings rate, debt-to-income, goal progress and protection basics; generic ways to raise it; never a credit score; no product recommendations (matrix: Wellness score row) | G-L1 sign-off on the formula and copy |
| Cross-account goal timelines and on-track plans | Extends E2e from the nominated account to all consented accounts | AA data and DPIA |
| Plain-language guidance | Scripted, reviewed explanations of the user's own picture, within the §6 matrix | Counsel review of the copy library |
| Optional consumer subscription | Pays for the platform alongside employer fees; covenant unchanged, no data sales, commissions or ads | Consumer-tier pricing |
| Own licence (for example SEBI investment-adviser registration) | A later option, not decided | Founder decision and counsel advice |

**Permanently off the roadmap:** brand vouchers, adviser referrals, coins with cash value, prize-linked or chance-based rewards, and any commission revenue. Bringing any back would need an explicit founder decision and must fit the covenant (exploration summary §4, §8; plan v3 step 0.1).

## Open decisions

- **Eligibility mechanism and legal-name source** (E1, E3): Proposed; G-L3 and the contract decide.
- **Account-change payment policy** (E3): Proposed; G-L2 and G-L3 decide.
- **Beneficiary disclosure controls** (P2): Proposed; G-L3 and the contract decide.
- **Participation payment, arm A only or all arms** (E4, E6): default arm A only, pending G-S and final registration.
- **Research withdrawal and when the participation payment is due** (E9): Proposed default; ethics committee and G-L3 decide; uncertain.
- **Habit streak rules** (E7): Proposed; product founder decides before build.
- **Quiet-hour times** (E8): to be decided.
- **Goal data model** (`Goal`, `GoalAllocation`, `programme_year` on H) and goal analytics events (E2, §7): Proposed; settled with the architecture before build.
- **Shortfall re-allocation suggestion** (E2b) and **Emergency-jar archiving** (E2d): Proposed; product founder decides.
- **Goal-order suggestions from user inputs** (E8): amber; needs G-L1 approval before it ships.
- **Goals-reached counts in employer reports** (P4): suppressed totals only; G-L3 confirms.
- **Goal notification specifics** (§7): Proposed; counsel reviews them against the dark-patterns guidelines at G-L1.
- **Growth boundary** (§3a): G-L1 confirms G-Learn, G-Calc and G-Ready stay outside SEBI's adviser and research-analyst rules **[assumption — verify]**; labelled example rates and amount suggestions are amber.
- **G-Ready unlock rule** (§3a): Proposed; the product founder and G-L1 decide. It uses verified AB at the last accepted cutoff against 1 month of essential costs, never the jar split.
- **Calculator inputs stay on the device** (§3a): Proposed.
- **Ready-to-grow pilot hold-back** (§3a): the statistician confirms it at G-S; the registration discloses it.
- **Growth analytics events** (§3a): Proposed.
- **Fee-only advice after the pilot** (§9): Proposed only, not decided.
- **On-track calculation** (E2e): the "recent saving" window, tolerance band and early-state copy are Proposed; product founder decides before build.
- **AA for pilot verification** (§9): decided, yes. Still open: the partner, and the agreement of counsel and the statistician by G-V.
- **Phase 4 scope, budget and capabilities** (§9.1): Proposed; no fixed scope or budget; built only after Phase 3 Go and all Phase 4 gates.
- **Wellness score formula and investment display** (§6, §9.1): G-L1 sign-off before Phase 4; weighting from the user's risk data and holdings summaries are amber.
- **Baseline review time and resumable onboarding** (E1): Proposed, up to 1 business day.
- **Final employer-report controls** (P4): G-L3 requirement; schema fixed before build.
- **Any HR need to see an enrolment list** (P1): not allowed today; would need G-L3 and the contract.
