# 06. Money flow, award rule and ledger

How employer money reaches a participant's savings account without passing through us, how each award is computed, and how every award line is tracked until it is settled.

Source: plan v3 §2a (money flow, routes, timing, current-state model, reconciliation, edge cases), §2b (high-water rule, worked examples, evidence, binding), §2d (payroll files, beneficiary set-up, data-flow map), §2e (participant-funding mechanism), §2f (arms and participation payment).

Related: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [05-security-privacy.md](05-security-privacy.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md).

---

## 1. Parties and the "we never hold money" principle

Five parties take part in the money flow (plan §2a):

| Party | Role in the money flow |
|---|---|
| **Employee** (participant) | Owns the salary account and a separate nominated savings account, in their own name. Moves their own money with their own UPI app. |
| **Finance 101** (working name), the app operator | Computes awards, builds files, reconciles and reports in aggregate. **Never holds money.** Never sees a UPI PIN or OTP. |
| **Programme owner (HR)** | Owns the programme at the employer. Sees suppressed aggregate reports only and never sees who enrolled. |
| **Payroll approver** (authorised payroll roles only) | Approves each payroll file, sets up beneficiaries, and pays from the employer's bank. Sees each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus a one-time account number and IFSC at beneficiary set-up. |
| **Authorised payout provider** | Used only under P-Provider, which is out of the MVP. |

The principle is simple. Employer money never enters our accounts. The match, starter, participation payments and on-cost are the employer's money. They never pass through our accounts or appear in our revenue (plan §2e). Our only revenue is the employer's service fee. G-L1 must confirm whether any route needs RBI authorisation **[assumption — verify]**.

No employer role ever sees balances, transactions, withdrawals, statements, debts, or individual app usage or engagement (see [05-security-privacy.md](05-security-privacy.md)).

The company never pays participant amounts from its own funds, even if an employer defaults. In that case we escalate under the contract and tell affected participants plainly what is owed and by whom (plan §2e).

### Money flow diagram

Solid arrows are money. Dotted arrows are data or instructions. No solid arrow touches Finance 101.

```mermaid
flowchart LR
    subgraph EMPSIDE["Employee"]
        SAL["Salary account"]
        UPI["Employee's UPI app"]
        NOM["Nominated savings account (own name, not salary)"]
    end
    subgraph EMPLOYER["Employer"]
        HR["Programme owner (HR)"]
        PAY["Payroll approver"]
        EBANK["Employer bank"]
        FUND["Secured participant funds (approved mechanism)"]
    end
    subgraph CO["Finance 101 (app operator, holds no money)"]
        APP["Employee app"]
        BE["Backend and ledger"]
        PORTAL["Employer portal"]
    end

    SAL -->|"Employee's own saving"| UPI
    UPI -->|"Employee's own saving"| NOM
    FUND -->|"Funds the payout"| EBANK
    EBANK -->|"Bulk transfer with programme narration (P-Bank)"| NOM

    APP -.->|"Payday nudge, opens UPI app"| UPI
    NOM -.->|"Bank-generated statement uploaded by employee"| APP
    APP -.->|"Evidence"| BE
    BE -.->|"Award lines"| PORTAL
    PORTAL -.->|"Payroll file (beneficiary references)"| PAY
    PAY -.->|"Approves and instructs payment"| EBANK
    PAY -.->|"Status file"| PORTAL
    PORTAL -.->|"Suppressed totals"| HR
```

---

## 2. The three payout routes

Route names are P-Bank, P-Slip and P-Provider. They are not the pilot arms (A, B, C), which are described in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

| Route | Former name | How the employer pays | When used |
|---|---|---|---|
| **P-Bank** | A2 | Bulk bank transfer from the employer into the nominated account, with a fixed narration made of the programme code and the cycle | **Every efficacy pilot.** The default route |
| **P-Slip** | A1 | A gross payslip line inside net salary | **Operational pilots only.** No efficacy claim and no "employee-funded" claim |
| **P-Provider** | B | An authorised provider pays from an account the employer owns and prefunds **[assumption — verify]** | **Out of the MVP** |

**Why P-Bank for efficacy.** The fixed narration makes every employer credit identifiable on the participant's statement, so it can be excluded from the adjusted balance (§4). That is what lets us measure the employee's own saving. The cost is that employer finance holds the participant's account number and IFSC from beneficiary set-up onwards. Privacy controls for that are in [05-security-privacy.md](05-security-privacy.md).

**Why P-Slip can't measure efficacy.** Once a payslip award is moved into the fund, it can't be told apart from the employee's own money. P-Slip awards use the same high-water rule, but computed on total fund growth.

**One route for efficacy.** Every employer counted towards the efficacy sample uses P-Bank. If gate G-R fails for P-Bank, the efficacy study can't run as designed, and the founders choose between operational pilots on P-Slip (priced as such, no efficacy claims), a redesign that measures total balance growth (registered separately), or stopping.

---

## 3. The cycle timeline

The employer's payroll calendar alone defines the cycle. Each employer fixes two dates at onboarding, held as `Programme.pay_calendar`:
- **P_k**: payday for cycle k (the employer's payroll date).
- **C_k**: the payroll input cut-off for cycle k.

P_k, T_k, file deadlines and research windows all come from this calendar. **The participant can't change their payday** (plan §3 item 2, amended 2026-12-21). They may set a reminder preference (day and time), held separately as `Employee.reminder_pref`. It only controls when the payday nudge fires; it never moves P_k, T_k or any deadline.

| Event | When |
|---|---|
| Cutoff **T_k** (balance snapshot) | P_k + 7 days |
| Evidence due | T_k + 5. Late evidence is accepted until T_{k+1}; its award is paid a cycle later and flagged |
| Review and award | By T_k + 10 |
| File approved | Before C_{k+1}; otherwise it rolls to the next run |
| Paid | P_{k+1}, or P_{k+2} if rolled. The award stays dated to cycle k |
| Status and reconciliation | P_{k+1} + 3 business days |

In plain terms: on payday the employee saves; a week later we take the balance snapshot; the employee has five days to upload a statement; we review and fix the award within ten days of the cutoff; payroll approves it before the next cut-off; and the money lands on the next payday.

### One P-Bank cycle

```mermaid
sequenceDiagram
    participant EMP as Employee
    participant APP as App
    participant BE as Backend
    participant OPS as Ops reviewer
    participant PAY as Payroll approver
    participant BANK as Employer bank
    participant NOM as Nominated account

    Note over EMP,NOM: Payday P_k from the employer pay calendar
    APP->>EMP: Local notification "It's payday" at the reminder preference (no amount)
    EMP->>APP: Choose Move, Half or Skip
    APP->>EMP: Open UPI app (Android) or show details to copy (iOS)
    EMP->>NOM: Employee moves own money via UPI
    EMP->>APP: Done, It failed, or Later
    Note over EMP,NOM: Cutoff T_k = P_k + 7 days
    EMP->>APP: Upload bank-generated statement (due T_k + 5)
    APP->>BE: Evidence with metadata stripped
    BE->>BE: Global dedupe and account-hash check
    BE->>OPS: Queue item (arm label hidden)
    OPS->>BE: Accept, reject or flag closing balance at T_k
    BE->>BE: Compute AB, G_k, Match_k and H_k
    BE->>BE: Award liability projects to awarded (by T_k + 10)
    BE->>BE: Generate one immutable file version, one payout attempt per liability
    BE->>PAY: File in MFA portal session (48 hours, one use, watermarked)
    PAY->>BE: Approve file before C_(k+1)
    PAY->>BANK: Instruct bulk transfer with programme narration
    BANK->>NOM: Credit gross award on P_(k+1)
    PAY->>BE: Upload status file
    BE->>BE: Status-file hash check, replay is a no-op
    BE->>BE: Parse, reconcile, delete status file (P_(k+1) + 3 business days)
    BE->>APP: Award state update
    APP->>EMP: ₹X from your employer, before tax
```

The app shows the gross amount, "₹X from your employer, before tax". An expected net figure appears only when payroll supplies an authoritative calculation. Otherwise the app adds "Tax is deducted as your payroll applies it" (plan §2a).

---

## 4. The high-water-mark reward rule

### Definitions (plan §2b)

- **Credits_t**: cumulative employer credits identified on statements since the baseline, net of any reversals. For P-Bank these are the *actual* amounts credited with the programme narration, whatever the gross award was. Transfers in from a former nominated account also count here.
- **AB_t (adjusted balance)**: the balance at time t minus Credits_t.
- **H_0**: AB at the baseline.
- **H (high-water mark)**: the highest adjusted balance observed at an accepted cutoff **within the current programme year**. It resets at each programme-year renewal (below). It includes growth above the cap that earned no extra payment. In the lump-sum example below only ₹500 is paid at T_1, but H becomes ₹5,000.
- **G_k** is reserved for AB(T_k) − H_{k−1}. The simple change since the previous cycle, used in analytics, is called **ΔAB** ([07-pilot-and-analytics.md](07-pilot-and-analytics.md)).

### Formulas

For each cycle k:

```
G_k     = AB(T_k) − H_{k−1}
Match_k = min(cap, 50% × max(0, G_k))
H_k     = max(H_{k−1}, AB(T_k))

At each programme-year renewal, before the new year's first cutoff:
H       = AB(T_last)       # AB at the previous year's last accepted cutoff
                           # (annual reset, multi-goal amendment)
```

The new year's first cutoff is then scored as normal against that reset H, so growth from the previous year's last accepted cutoff earns a match (plan §2b, clarified 2026-12-21).

**One account, all goals.** The participant keeps one nominated account and splits its balance across goal jars in the app (an Emergency jar by default, plus any cash savings goals they name). The split is declared by the user and never verified. **The match is paid on total account growth above H, for all goals together, with the same ₹500 cap per cycle. It is never split by goal.** The employer funds saving, not specific purchases. Everything in this document (AB, H, evidence, files) works at account level; goals never appear in payroll files, status files or the ledger. See [02-features.md](02-features.md) for goal jars.

**Phase 4 aggregation doesn't touch the match (all-in-one vision amendment).** From Phase 4, which is built only after a Phase 3 Go, the app may show balances, expenses and read-only investments from other accounts through a regulated Account Aggregator (AA) partner (Proposed; see [09-vision-and-platform.md](09-vision-and-platform.md)). That data is **display only**. It never changes the match rule: the match still uses the nominated account's AB, H and the rules in this section.

**AA balances for verification (decided 2026-12-21).** Verified AA balances replace statement uploads for consenting pilot users. It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned. Only the **evidence source** changes, from an uploaded bank-generated statement to an AA-verified balance of the nominated account. The H rule, the formulas and every worked example stay the same.

**Award types.** The commercial package is match-only. The pilot has three award types, each its own liability:
- **match**: arms B and C, cap ₹500 a cycle;
- **starter**: arm C only, ₹500 in the first payroll after enrolment;
- **participation payment**: a fixed ₹1,000. Paying **arm A only is the default pending G-S and final registration**; paying all arms is the alternative. Eligibility is configurable per arm in the rule version, so either case can be run without code changes. The payment becomes due at T_3 to participants in an eligible arm who are still randomised and haven't withdrawn from the research on that date (Proposed default, see §11). Leavers are paid in final settlement.

Arm A gets no match. See §11 for both budget cases and [07-pilot-and-analytics.md](07-pilot-and-analytics.md) for the arms.

### Properties

- **H only rises within a programme year.** Money that was withdrawn and put back can never earn twice in that year.
- **H resets once a year.** At each annual renewal, H resets to the adjusted balance at the previous programme year's last accepted cutoff (plan §2b, multi-goal amendment). Growth from there to the new year's first cutoff earns a match as normal, so someone who spent a goal's money can earn again on new saving. This re-rewards at most one year's growth once, and the per-cycle cap still bounds the cost. The 3-cycle pilot falls inside one programme year, so it is unaffected, and all the plan's worked examples stay valid.
- **Withdrawals are never questioned**, never reverse an earned award, and never lower H. Spending a goal's money and marking the goal reached is celebrated as a completed goal (user-declared) and never claws back a match. Moving money out to invest is treated the same way: an ordinary withdrawal that earns nothing and claws back nothing (§10).
- **No carry-forward.** Growth above the cap in one cycle doesn't carry into later cycles, which keeps the employer's cost predictable. Carry-forward is an option the founders can add later.
- **The research outcome is separate.** The primary outcome is AB at T_3 minus AB at baseline, at least ₹1,500. It doesn't use H, so the payment rule can't distort it. The two can diverge in withdraw-and-rebuild cases, and the analysis reports how often.

### Worked examples (plan §2b, reproduced exactly)

Arm B; cap ₹500 a cycle; baseline AB = ₹0, so H_0 = ₹0.

| Case | T_1 | T_2 | T_3 | Matches |
|---|---|---|---|---|
| Steady saver | AB ₹1,000 | AB ₹2,000 | AB ₹3,000 | ₹500, ₹500, ₹500 |
| Lump sum | AB ₹5,000 | ₹5,000 | ₹5,000 | ₹500, then 0, then 0 (no carry-forward) |
| Withdraw and rebuild (R2 #5) | Deposits ₹500: AB ₹500, H ₹500 | Withdraws ₹500: AB ₹0, H stays ₹500 | Redeposits ₹500: AB ₹500, so G = 0 | ₹250, 0, 0. v2's formula paid ₹250 again at T_3 |
| Late evidence | No statement for T_1 | A statement covering T_1 and T_2 arrives before T_2's deadline | — | Cycle 1 is computed from the T_1 balance on that statement and paid a cycle late. If T_1 can't be read, cycle 1 earns nothing and growth is measured at T_2 against H_0 |
| Employer-credit reversal | Match ₹250 credited, then returned by the bank | — | — | Credits_t falls by ₹250 when the return posts, so AB is unchanged. The line moves to `failed_retry_due` |
| Tax withholding | Gross award ₹500; TDS taken through salary; ₹500 credited by P-Bank | — | — | The ₹500 credit is excluded. If payroll nets the TDS off the transfer instead (say ₹450 credited), ₹450 is excluded. Either way the exclusion uses the actual credit |
| Account change | At T_1, old account AB ₹2,000, H ₹2,000 | Change verified mid-cycle: the old account's final AB is frozen at ₹2,000. The new account's baseline balance B_new is ₹300 | New account balance ₹1,800, including ₹1,000 moved from the old account | AB = 2,000 (frozen) + (1,800 − 300 − 1,000 transferred in) = ₹2,500; G = ₹500 → match ₹250 |

Reading the steady saver: at T_1, G = 1,000 − 0 = 1,000, so the match is min(500, 500) = ₹500 and H becomes ₹1,000. The same happens at T_2 and T_3.

Reading the lump sum: at T_1, G = 5,000, so 50% is ₹2,500, capped to ₹500. H becomes ₹5,000. At T_2 and T_3, G = 0.

**New example: a goal is spent, then saving resumes in the next programme year.** The first three rows follow the clarified plan v3 §2b example; the last row is illustrative. Arm B rules, cap ₹500 a cycle.

| Point | What happens | AB | H after | Match |
|---|---|---|---|---|
| During year 1 | User saves towards a goal | up to ₹10,000 | ₹10,000 | (as earned) |
| Last accepted cutoff of year 1 | User spends the goal's money and marks the goal reached. Celebrated, never questioned | ₹0 | ₹10,000 (H never falls within a year) | 0 |
| Renewal | H resets to AB at year 1's last accepted cutoff | — | **₹0 (reset)** | — |
| First cutoff of year 2 | User has saved ₹1,000 | ₹1,000 | ₹1,000 | G = 1,000 − 0 = ₹1,000, so 50% = ₹500 → **₹500** |
| Next cutoff, year 2 | User saves ₹800 more | ₹1,800 | ₹1,800 | G = ₹800 → **₹400** |

Without the reset, G at the first cutoff of year 2 would be 1,000 − 10,000 < 0, and nothing would be matched until the account passed ₹10,000 again. Earned matches from year 1 are never clawed back.

**Account-change rule.** It needs the old account's statement up to the change date, and the transfer from the old account must be identifiable on the new statement. If either is missing, the new account starts fresh: H_new equals AB_new at verification, and the frozen balance is dropped from later cycles. Any change to the account or VPA restarts verification and starts a 7-day hold. How open award lines are paid during a change is in §6.2.

### Award engine pseudocode

The plan fixes the rule; the code structure below is **Proposed (not yet decided)** and follows the record model in §7 (also used in [04-architecture.md](04-architecture.md)). Amounts are in paise to avoid rounding drift (Proposed). Nothing here updates a row in place: every step appends an event, and the current state and H are projections over those events.

```text
CAP  = 500_00           # ₹500 per cycle, arms B and C (paise)
RATE = 0.5

# Records (append-only):
#   AccountSegment(id, participant, opened_at, baseline_balance, closed_at,
#                  frozen_ab or null)
#   EmployerCredit(id, segment, date, amount_actually_credited, narration,
#                  reverses -> EmployerCredit or null)
#   OwnAccountTransferIn(id, to_segment, from_segment, date, amount)
#   AwardLiability(id, participant, cycle, award_type, gross, rule_version)
#       unique (participant, cycle, award_type) among non-superseded
#   HighWaterReset(participant, H, programme_year, reason)
#   Goal and GoalAllocation records exist in the app (Proposed) but are
#   never read here: the award engine is account-level only.

function credits(seg, until):
    # actual credited amounts with programme narration, net of reversals
    return sum(c.amount for c in EmployerCredit(seg) if c.date <= until)
         - sum(r.amount for r in reversals(seg) if r.date <= until)

function adjusted_balance(participant, t):
    ab = 0
    for seg in participant.account_segments(open_at_or_before=t):
        if seg.closed_at <= t and seg.frozen_ab is not null:
            ab += seg.frozen_ab                       # old account, frozen
        else if seg.closed_at > t or seg.closed_at is null:
            bal      = statement_balance(seg, t)      # from accepted evidence
            moved_in = sum(x.amount for x in OwnAccountTransferIn(to=seg)
                           if x.date <= t)
            ab += bal - seg.baseline_balance - credits(seg, t) - moved_in
    return ab
    # First segment: baseline_balance = 0, so H_0 = AB at baseline.

function high_water(participant, before_cycle):
    # Projection over append-only events, scoped to the programme year.
    # Start point = the latest of: H_0, the last HighWaterReset
    # (annual renewal or account-change fresh start).
    start = latest_reset_or_baseline(participant, before_cycle)
    return max(start.H,
               AB at each accepted cutoff T_j after start, j < before_cycle)
    # Goals play no part: H is account-level, for all goals together.

function on_account_change_verified(participant, old_seg, new_seg):
    append HoldStarted(participant, days=7, reason="account_change_hold")
    apply_account_change_policy(participant)          # §6.2
    if has_statement_to_change_date(old_seg) and transfer_identifiable(new_seg):
        append SegmentClosed(old_seg, frozen_ab=segment_ab(old_seg, change_date))
        append SegmentOpened(new_seg, baseline_balance=balance_at_verification)
        # H unchanged; segments are summed
    else:
        append SegmentClosed(old_seg, frozen_ab=null)  # dropped from later cycles
        append SegmentOpened(new_seg, baseline_balance=balance_at_verification)
        append HighWaterReset(participant,
                              H=adjusted_balance(participant, verification_date))

function compute_match(participant, k):
    if participant.arm not in rule_version.match_arms: return none
    if liability_exists(participant, k, "match"): return existing   # idempotent
    if cycle_closes_after(participant.last_working_day, k): return none
    ev = accepted_evidence_covering(participant, T[k])
    if ev is none:
        if now() < T[k+1]: return wait_for_late_evidence
        return none            # cycle earns nothing; H unchanged (zero line: open)
    if is_first_cutoff_after_renewal(participant.programme, k):  # year 2 onwards
        # Annual reset: H = AB at the previous year's last accepted cutoff,
        # applied before this cutoff is scored, so growth since then earns.
        last = last_accepted_cutoff(participant, programme_year=year_of(k) - 1)
        append HighWaterReset(participant, H=last.ab,
                              programme_year=year_of(k), reason="annual_renewal")
    ab = adjusted_balance(participant, T[k])
    H  = high_water(participant, before_cycle=k)       # sees the reset above
    G  = ab - H
    m  = min(CAP, RATE * max(0, G))                    # all goals, one cap
    append CutoffAccepted(participant, k, ab)          # feeds the H projection
    L  = append AwardLiability(participant, k, "match", m, rule_version)
    append StateEvent(L, "computed")
    if any_hold(participant) or ev.flagged:
        append StateEvent(L, "held", reason_code)
    else:
        append StateEvent(L, "awarded")
    return L

function participation_payment_due(participant):
    # Proposed default, pending ethics and G-L3 (§11)
    if participant.arm in rule_version.participation_arms
       and participant.randomised and not withdrawn_on(participant, T[3]):
        append AwardLiability(participant, cycle=3, "participation", 1000_00)
```

Notes on the pseudocode:
- Evidence for each cycle is computed in cycle order. Late evidence for T_1 is processed before T_2, so H is correct when T_2 is computed.
- If late evidence makes the T_1 balance unreadable, cycle 1 earns nothing and T_2 is measured against H_0, as the plan states.
- Whether a zero-amount line is posted for a cycle with no award is **Proposed (not yet decided)**. Posting one keeps an explicit record per cycle.

---

## 5. Evidence, binding and controls (summary)

Full detail is in [05-security-privacy.md](05-security-privacy.md); the parts the ledger depends on are:

- **Evidence standard:** a bank-generated statement, preferably a downloaded PDF, showing a masked account number matching the nominated account, the holder's name, a date range covering the cutoff, and the closing balance and transactions. Single-line crops are rejected. At T_3 we request one statement from baseline to T_3 and cross-check it.
- **Binding the destination:** where the UPI app supports paying to account number and IFSC **[assumption — verify]**, the UPI destination is built from the verified details. A user-entered VPA is accepted only if the G-V harness proves a binding method that shows *payments to the VPA* land in the nominated account.
- **Global duplicate detection:** file hashes, image fingerprints, keyed hashes of transaction references, and one participant per account via a keyed hash of account number and IFSC.
- **Gate G-V:** at most 1 forgery accepted out of at least 100, genuine rejections at most 10%, the high-water engine reproduces every scripted case above, and destination binding has no false pass. If G-V fails, no cash is conditioned on evidence.

---

## 6. The award current-state model

Every award line (match, starter or participation payment) is in exactly one state at a time (plan §2a).

**Liability versus payout attempt (Proposed, see §7).** An "award line" is one immutable **award liability**: what the employer owes for one participant, cycle and award type. Each time that liability is put in a payroll file, a separate **payout attempt** (a payroll file line) is created. A retry after a failure is a new payout attempt in a new file, against the same liability. The state shown below is a **derived projection** over append-only events, not a field anyone edits:
- before filing, it comes from the liability's own events (`computed`, `held`, `awarded`, `superseded`);
- after filing, it is the state of the latest payout attempt (`in_file` through `alt_account_required`, and the terminal states).

| Group | State | Meaning |
|---|---|---|
| Outstanding | `computed` | Calculated; not yet fixed |
| Outstanding | `held` | Reason code: evidence flag, leaver check or account-change hold |
| Outstanding | `awarded` | Gross amount and rule version fixed |
| Outstanding | `in_file` | In a payroll file, with file ID and hash |
| Outstanding | `approved` | Approved by payroll |
| Outstanding | `payslip_recorded` | Gross line recorded on the payslip for TDS (per G-L2) |
| Outstanding | `transfer_initiated` | Batch and line reference issued |
| Outstanding | `pending` | Bank has not confirmed |
| Outstanding | `failed_retry_due` | Failed or returned; one retry is due in the next run |
| Outstanding | `alt_account_required` | Second failure. The participant is asked to verify an alternate account in their own name; the amount stays owed |
| Terminal | `credited` | Bank confirms the credit |
| Terminal | `paid_in_final_settlement` | The leaver was paid through final settlement |
| Terminal | `rejected` | Payroll rejected it before payment, with a reason. Followed by a corrected line, or by escalation under the contract |
| Terminal | `superseded` | Replaced by a corrected line; its negative entry is posted |
| Terminal | `lapsed` | Only if G-L2 explicitly permits it for that award type, and only after the alternate-account and final-settlement routes are exhausted |
| Terminal | `recovered` | An overpayment was recovered as G-L2 allows |

### 6.1 Allowed transitions

The plan names the states and their meanings, and (as amended 2026-12-21) the only two exits from a terminal state: `credited` → `failed_retry_due` on a bank return after credit, and `credited` → `recovered`. The rest of the transition table below is derived from those meanings and is **Proposed (not yet decided)** until the ledger is designed against the G-L2 opinion.

| From | To | Trigger |
|---|---|---|
| `computed` | `awarded` | Evidence accepted, no hold |
| `computed` | `held` | Evidence flag, leaver check or account-change hold |
| `held` | `awarded` | Hold cleared |
| `held` / `computed` / `awarded` | `superseded` | Correction posts a replacement line |
| `awarded` | `in_file` | Included in a generated payroll file |
| `in_file` | `approved` | Payroll approves the file |
| `in_file` / `approved` | `rejected` | Payroll rejects the line before payment |
| `approved` | `payslip_recorded` | Gross recorded on payslip for TDS, where G-L2 requires it |
| `approved` / `payslip_recorded` | `transfer_initiated` | Batch and line reference issued |
| `transfer_initiated` | `pending` | Awaiting bank confirmation |
| `transfer_initiated` / `pending` | `credited` | Bank confirms |
| `transfer_initiated` / `pending` / `credited` | `failed_retry_due` | First failure or return (a return after credit is the reversal case in §4), logged with the bank reference |
| `failed_retry_due` | `in_file` | Retry: a new payout attempt in the next run's file |
| `failed_retry_due` (on second failure) | `alt_account_required` | Second failure |
| `alt_account_required` | `in_file` | Alternate account in the participant's own name verified; new payout attempt |
| `in_file` / `approved` | `superseded` | Pulled by payroll during an account change (§6.2); re-issued as a new liability line |
| any outstanding state | `paid_in_final_settlement` | Participant left; paid in final settlement |
| `alt_account_required` | `lapsed` | Only if G-L2 permits, after alternate-account and final-settlement routes are exhausted |
| `credited` | `recovered` | Overpayment recovered as G-L2 allows |

```mermaid
stateDiagram-v2
    [*] --> computed
    computed : Outstanding, calculated not fixed
    held : Outstanding, reason-coded hold
    awarded : Outstanding, gross and rule version fixed
    in_file : Outstanding, in payroll file with ID and hash
    approved : Outstanding, approved by payroll
    payslip_recorded : Outstanding, gross on payslip for TDS
    transfer_initiated : Outstanding, batch and line reference issued
    pending : Outstanding, bank not confirmed
    failed_retry_due : Outstanding, one retry due next run
    alt_account_required : Outstanding, second failure, amount still owed
    credited : Terminal, bank confirms credit
    paid_in_final_settlement : Terminal, leaver paid in final settlement
    rejected : Terminal, payroll rejected before payment
    superseded : Terminal, replaced by corrected line
    lapsed : Terminal, only if G-L2 permits
    recovered : Terminal, overpayment recovered

    computed --> awarded
    computed --> held
    held --> awarded
    computed --> superseded
    held --> superseded
    awarded --> superseded
    in_file --> superseded
    approved --> superseded
    awarded --> in_file
    in_file --> approved
    in_file --> rejected
    approved --> rejected
    approved --> payslip_recorded
    approved --> transfer_initiated
    payslip_recorded --> transfer_initiated
    transfer_initiated --> pending
    transfer_initiated --> credited
    pending --> credited
    pending --> failed_retry_due
    transfer_initiated --> failed_retry_due
    credited --> failed_retry_due
    failed_retry_due --> in_file
    failed_retry_due --> alt_account_required
    alt_account_required --> in_file
    held --> paid_in_final_settlement
    awarded --> paid_in_final_settlement
    failed_retry_due --> paid_in_final_settlement
    alt_account_required --> paid_in_final_settlement
    alt_account_required --> lapsed
    credited --> recovered
    credited --> [*]
    paid_in_final_settlement --> [*]
    rejected --> [*]
    superseded --> [*]
    lapsed --> [*]
    recovered --> [*]
```

The diagram shows the main leaver paths only; per the table, any outstanding state may move to `paid_in_final_settlement`. Each arrow into `in_file` from `failed_retry_due` or `alt_account_required` is a new payout attempt against the same liability.

### 6.2 Account-change policy, state by state

**Proposed (not yet decided); decided by G-L2 and G-L3.** When a participant changes their nominated account, every open line follows this table. Verification and the 7-day hold are as in §4 and [05-security-privacy.md](05-security-privacy.md).

| Line state at the change | What happens |
|---|---|
| Not yet in a file (`computed`, `held`, `awarded`) | Held (`held`, reason account-change hold) until the new account is verified, then filed to the new account |
| `in_file` or `approved`, not yet initiated | Payroll is asked to pull the line. A pulled line is `superseded` and re-issued to the new account. If payroll can't pull it, it is paid to the old verified account, **unless** the change is flagged as possible takeover (raised through recovery, or reported by the user); then payroll must pull it |
| `transfer_initiated` or `pending` | Completes to the old account; it can't be recalled |
| Returned transfers | Go to `failed_retry_due` and are retried to the new account once it is verified |

The recovery rule "payouts continue to the verified account" applies to device or phone-number recovery only. It does not govern account changes.

**Other routes.** P-Slip has its own row set (`in_run` → `run_finalised` → `settled_in_net_pay`) with the same invariants. P-Provider adds `requested`, `accepted`, `processing` and `reversed`, driven by webhooks with an idempotency key of file ID plus line ID. Neither is in the efficacy build.

---

## 7. Signed ledger entries and corrections

Plan v3 fixes the principles: entries are **append-only and signed**, and **a correction never edits a line**. It posts a negative entry against the original (moving it to `superseded`, current amount zero) and a new positive line that references it.

### 7.1 Record model (Proposed, shared with [04-architecture.md](04-architecture.md))

| Record | What it holds | Notes |
|---|---|---|
| `AwardLiability` | Participant, cycle, award type, gross amount, rule version, link to the line it supersedes | Immutable. One non-superseded liability per participant, cycle and award type |
| `PayoutAttempt` / `PayrollFileLine` | Liability, attempt number, file ID and version, beneficiary reference, batch and line reference, bank reference | One per filing of a liability; a retry is a new attempt |
| `PayrollFile` | Employer, run, version, file hash, line count, total | Immutable once generated |
| `StatusUpload` | File ID, status-file hash, parsed outcomes | The raw file is deleted after parsing |
| `LedgerEvent` | Signed, append-only events: state changes, amounts posted, holds, corrections | The current state is a projection over these |
| `AccountSegment` | One per nominated account: opened and closed dates, baseline balance, frozen AB | Needed for the account-change rule |
| `EmployerCredit` | Amount actually credited, date, narration, link to the credit it reverses | Feeds Credits_t, including reversals and TDS netting |
| `OwnAccountTransferIn` | Transfer from a former nominated account into the new one | Excluded from AB |

There is **no mutable state field**. "Current state" is always computed from the events.

### 7.2 Idempotency (Proposed)

| Operation | Unique key | Effect of a repeat |
|---|---|---|
| File generation | Employer + run + version | Only **one active immutable file version** per employer and run. Regenerating returns the same file; a new version is only made by voiding the old one with a logged reason, and only before approval |
| File line | Liability + attempt | A liability can't appear twice in one run |
| Status upload | Hash of the status file | Replaying the same file is a no-op |
| Bank outcome | Bank reference | A credit or return already applied is never applied twice |

### 7.3 Why this matters

A system fault here is not only a records problem. A duplicate or wrong payroll file can cause a wrong transfer of the employer's money. The keys above, the one-active-version rule, the reconciliation gate in §8 and the restore rule in §8.1 exist to prevent that.

Every award computation and state change is also written to the audit log (pseudonymous IDs, no amounts in logs).

---

## 8. Reconciliation invariants (P-Bank)

Terminal means no further *planned* step. Exactly two bank-driven events can move a terminal line, and each is logged with the bank reference: a bank return after credit (`credited` → `failed_retry_due`), and an overpayment recovered under G-L2 (`credited` → `recovered`). Plan v3 §2a was amended on 2026-12-21 to say this. No other terminal state ever changes.

| Level | Invariant |
|---|---|
| **Per line** | The signed sum of a line's entries equals its current amount. A superseded line's current amount is zero, so a voided original and its replacement are never double-counted |
| **Per file** | The file total equals the sum of current amounts across all lines in the file, grouped by state as (`credited` + `paid_in_final_settlement` + `recovered`) + (`in_file` + `approved` + `payslip_recorded` + `transfer_initiated` + `pending` + `failed_retry_due` + `alt_account_required`) + `rejected` + `lapsed` |
| **Per participant** | Total awarded equals total paid plus outstanding plus lapsed |

**What each invariant counts (Proposed, see §7).** The per-file invariant counts the **payout attempts** in that file. The per-participant invariant counts **liabilities**. So a liability that failed in one file and was retried in the next appears as an attempt in both files, but only once in the participant's totals.

**Any gap blocks the next file.** Monitoring alerts fire on reconciliation gaps, payout failures and lines stuck in `alt_account_required` (plan §4).

### 8.1 Restore safety (Proposed)

- Payment-state records (liabilities, payout attempts, files and status uploads) use point-in-time recovery with a near-zero recovery point, backed by a synchronous durable transaction log. Other data may use a 24-hour recovery point.
- After any restore, **file generation stays blocked** until a reconciliation against the employer's status records and bank references passes. This stops a restored system from regenerating or retrying a liability that was already paid.
- Backup or native-durability coverage is stated separately for the operational, research, audit and tester stores (see [04-architecture.md](04-architecture.md) and [05-security-privacy.md](05-security-privacy.md)).

---

## 9. Payroll file and status file

### Payroll file (plan §2d)

Contents are fixed by the plan; the layout is not.

| Field | Notes |
|---|---|
| Employee ID | Employer's own identifier |
| Name | As on the beneficiary record |
| Cycle | The cycle the award is dated to (stays k even if paid at P_{k+2}) |
| Award type | Match, starter or participation payment |
| Gross amount | The gross promise |
| Beneficiary reference | Set up once; **monthly files never carry account numbers** |

**Proposed (not yet decided) layout and extras:** file ID, file hash, line ID, rule version, programme narration string (programme code plus cycle), file-level total and line count, in CSV with a header row.

File controls:
- The portal generates the file on demand, as one immutable version per employer and run (§7.2). The link lasts 48 hours, works once per approver and is watermarked. Files are never sent by email.
- Under P-Bank, account details go to the employer once, at beneficiary set-up. **Proposed (G-L3 and the contract decide):** they are shown only inside an MFA-authenticated payroll session with step-up authentication, shown once, expire after 48 hours, never appear in URL parameters, are never cached (no-store), and every view is audit-logged. The employer adds the beneficiary and confirms.
- The employer deletes downloaded files when the run closes, except records the law requires. The approver confirms this when approving the next file.

### Status file

The plan says payroll sends status back and we parse uploaded status files, then delete them. Its fields are not specified in plan v3.

An uploaded status file is matched by its hash; uploading the same file again changes nothing (§7.2).

**Proposed (not yet decided) status file fields:** file ID, line ID (payout attempt), employee ID, outcome (approved, rejected with reason, payslip recorded, transfer initiated, credited, failed or returned), batch and line reference, bank value date, amount actually transferred (needed for the TDS-netting case), and failure or rejection reason code.

---

## 10. Edge cases

| Case | Handling |
|---|---|
| **Duplicates** | At most one liability per employee, cycle and award type. Global evidence dedupe and one participant per account hash stop the same money or account earning twice. Repeated file generation or status uploads are idempotent (§7.2) |
| **Account change** | Open lines follow the state-by-state policy in §6.2 (Proposed) |
| **Money moved out to invest** | An ordinary withdrawal (plan v3 growing-money amendment). No rule change: it is never questioned, never claws back a match, never lowers H, and earns nothing. Investing sits outside the match, and we don't track holdings outside the nominated account |
| **Leavers** | Earned awards and any participation payment due are paid in final settlement (`paid_in_final_settlement`). Leaving the employer is not withdrawal from the research. No new awards for cycles that close after the last working day. The account continues free, and the employer link is removed 90 days later |
| **Disputes** | Answered in-app within 5 business days. We own calculation, payroll owns payment execution, and the banks own UPI failures. A calculation error is fixed by a correction (§7) |
| **Failed transfer** | First failure or return: `failed_retry_due`, one retry in the next run. On a return after credit, Credits_t falls by the returned amount, so AB is unchanged |
| **Second failure** | `alt_account_required`. The participant verifies an alternate account in their own name; the amount stays owed |
| **Alternate account** | Verification follows the same name match and binding rules; a change restarts verification with a 7-day hold, notice to the old device and email, and employer beneficiary deactivation within 30 days |
| **Rejected by payroll** | `rejected` with a reason, followed by a corrected line or escalation under the contract |
| **Overpayment** | Recovered only as G-L2 allows (`recovered`). Withdrawals never reverse an earned award |
| **Lapse** | Only if G-L2 explicitly permits it for that award type, and only after the alternate-account and final-settlement routes are exhausted. **An earned award never lapses by default** |
| **Late evidence** | Accepted until T_{k+1}; paid a cycle later and flagged |
| **Rolled file** | Not approved before C_{k+1}: rolls to the next run, paid at P_{k+2}, still dated to cycle k |
| **Employer default** | Escalate under the contract; tell affected participants plainly what is owed and by whom. We never pay from our funds |

---

## 11. Participant-funding mechanism

Before enrolment, every employer obligation to participants must be secured by a mechanism G-L1 and G-L2 approve, without the money passing through the company (plan §2e; G0 condition 2). Obligations include match, starter, participation payments, tax and on-cost.

Options, in order of preference:
1. **Prepayment to an authorised third party**, such as an escrow or trustee, released against approved files **[assumption — verify]**.
2. **A ring-fenced budget the employer controls:** a dedicated cost centre approved by the CFO, plus an irrevocable written undertaking in the order form to pay all earned and participation amounts. Backed by a contractual remedy and, where counsel advises, a bank guarantee.
3. **Another mechanism** counsel approves.

**Pilot budget ceiling per employer** (250 enrolled at 2:2:1). Both cases must be fundable, because G-S and final registration decide which applies:

| Item | Arm A only (default pending G-S) | All arms (alternative) |
|---|---|---|
| Arm A: 100 × ₹1,000 participation payment | ₹1.0 lakh | ₹1.0 lakh |
| Arm B: 100 × ₹1,500 maximum match | ₹1.5 lakh | ₹1.5 lakh |
| Arm C: 50 × ₹2,000 (match plus starter) | ₹1.0 lakh | ₹1.0 lakh |
| Participation payment for arms B and C: 150 × ₹1,000 | — | ₹1.5 lakh |
| **Total** | **₹3.5 lakh plus on-cost** | **₹5.0 lakh plus on-cost** |

All amounts are secured under the mechanism.

**When the participation payment is due.** It is paid in the first P-Bank run after T_3, whatever the participant saved. **Proposed default, decided by the ethics committee and G-L3, and still uncertain:**
- it becomes due at T_3 to participants in an eligible arm who are still randomised and haven't withdrawn from the research on that date;
- a participant who withdraws from the research before T_3 is not paid;
- a participant who leaves the employer before T_3 without withdrawing is paid in final settlement;
- leaving the employer is not withdrawal from the research.

---

## Open decisions

1. **Account-change policy** (§6.2): Proposed; G-L2 and G-L3 decide.
2. **Transition table** (§6.1) beyond the two plan-defined terminal exits: Proposed until the ledger is designed against G-L2.
3. **Participation payment**: arm A only or all arms (G-S and final registration); when it becomes due on research withdrawal (ethics committee and G-L3).
4. **Record model, idempotency keys and restore rule** (§7, §8.1): Proposed; to be fixed with the architecture.
5. **Payroll and status file layouts** (§9): Proposed; confirmed in the payroll dry runs.
6. **Beneficiary disclosure controls** (§9): Proposed; G-L3 and the contract decide.
7. **Zero-amount line** for a cycle with no evidence: open.
8. **Whether any route needs RBI authorisation, and the funding mechanism**: G-L1 **[assumption — verify]**.
9. **Annual reset when year 1's last cutoff has no accepted evidence:** the rule uses the last *accepted* cutoff, which may be earlier in the year. Whether that is intended, or a fresh baseline statement is required at renewal, is open; the founders decide.
10. **What "programme year" means per employer** (renewal date versus each participant's enrolment anniversary): to be fixed in the order form.
11. **AA balances instead of statements for verification:** decided, yes, subject to the G-V conditions. Still open: the evidence controls for AA balances (§5). The award rule doesn't change. Only regulated financial-information users can receive AA data **[assumption — verify]**.
