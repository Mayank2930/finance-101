# 04. Architecture

Purpose: describe how Finance 101 (working name), a goal-based savings builder that helps employees save for every goal, then learn to grow it, with their employer adding to their savings, is built: its structure, modules, data, interfaces, jobs, environments and the decisions behind them.

Source: plan v3 multi-goal, growing-money and all-in-one vision amendments (2026-12-21), §2c "Growing money", "Investment display" and "Wellness score" rows, §4 (architecture outline), §2a (money flow, routes and states), §2b (verification and reward basis), §2d (procurement pack: data-flow map, audit log, backups), §3 (MVP spec), §1 (Phase 1 work breakdown); exploration summary §6 and §8.

Related documents: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [05-security-privacy.md](05-security-privacy.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md), [09-vision-and-platform.md](09-vision-and-platform.md).

**How to read this document.** Plan v3 §4 is an outline. It fixes the shape (a cross-platform app, a modular monolith, managed PostgreSQL, encrypted object storage, a separate research schema, write-once audit storage, a server-rendered employer portal, managed containers in an Indian cloud region) and the security baseline. Everything more detailed than that, such as entity fields, endpoint paths, job schedules and service names, is marked **Proposed (not yet decided)**. The named Phase 1 team will confirm or replace those proposals in its person-loaded estimate (plan v3 §1, G0 condition 5). No vendor or cloud provider has been chosen.

**Product shape in one paragraph.** Each participant nominates one savings account and keeps many goal jars in the app: an Emergency jar created by default, plus any cash savings goals they name (a phone, fees, travel, a festival, a wedding). Goals are labels; the user declares how the account balance is split across them, and that split is never verified. The match is paid on total account growth above H, with the same ₹500 cap per cycle, across all goals; it is never split by goal. One bank statement a month still covers everything (plan v3 multi-goal amendment).

Finance 101 also helps users grow their money: it teaches (growth lessons), gives tools (calculators that run on the device with rates the user enters) and hands off (a "ready to grow" checklist). It never advises, sells, links to, refers to or names a fund, bank or platform, and earns nothing from investing. Money moved out to invest is an ordinary withdrawal: never questioned, never clawing back a match, and earning nothing (plan v3 growing-money amendment).

---

## 1. Architecture principles

These principles come straight from plan v3 and the exploration summary. They constrain every later choice.

1. **We never hold money.** Employer money never enters our accounts, and we never see a UPI PIN or OTP (plan v3 §2a). The employee moves their own money in their own UPI app. The employer pays awards by bulk bank transfer from its own bank (route P-Bank). Our system computes, records and reports; it does not move funds. It does, however, issue the payment instructions (match files) that the employer's bank acts on, so a duplicate or wrong file could cause a wrong transfer; the ledger controls in §5 and ADR-01 exist to prevent that. G-L1 must confirm whether any route needs RBI authorisation **[assumption — verify]**.
2. **A privacy wall between employer and employee data.** One access statement applies everywhere:
   - **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
   - **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files, plus one-time account number and IFSC at beneficiary set-up.
   - **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.

   Reports follow a fixed, differencing-resistant schema with a minimum cell of 25 (§4.7). The wall is a property of the architecture, not only of the contract: the portal has no query path that returns an individual's balance, and the Programme owner role has no query path that returns any individual at all.
3. **India region for everything we store.** Our backend, object store, research store, audit store and backups live in India. Where the data-flow map says "India", that is a requirement each vendor's DPA must confirm in Phase 0 (plan v3 §2d).
4. **A modular monolith.** One deployable backend, split into modules with clear internal boundaries. This suits a team of three engineers and a 10-week build (plan v3 §1, §4) and keeps transactions simple for the ledger.
5. **Append-only, signed money records.** Each award is an immutable liability; payouts are separate attempts; every change is an append-only signed event, and the current state of a line is a derived projection over those events, never a mutable field. A correction never edits a line (plan v3 §2a). Detail is in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).
6. **Scripted, deterministic coach.** No free-form AI in the MVP, and no free text reaches any model (plan v3 §2c, §3). The coach is a set of reviewed flows with fixed buttons, served from a locked copy library.
7. **Minimum data, pseudonymous telemetry.** Logs and metrics use pseudonymous IDs and never contain amounts (plan v3 §4). Pseudonymous records are still treated as personal data (plan v3 §2d).
8. **Manual first, automate later.** Evidence review, employer admin, reconciliation follow-up and reports are manual or semi-manual in Phase 2 (plan v3 §3). The design leaves room for PDF parsing and Account Aggregator data later (plan v3 §2b automation path), without building them now.

---

## 2. System context

The system context shows Finance 101 and the people and systems it touches. Note what is absent: no arrow carries money through Finance 101.

```mermaid
flowchart LR
    EMP["Employee (participant)"]
    HR["Programme owner (employer HR)"]
    PAY["Payroll approver (employer payroll and finance)"]
    OPS["Ops reviewer and Support (our staff)"]
    F101["Finance 101 platform"]
    UPI["Employee's UPI app"]
    BANK["Employee's banks (salary and nominated savings account)"]
    EBANK["Employer bank portal"]
    PAYROLL["Employer payroll system"]
    SMS["SMS gateway (login codes only)"]
    PUSH["Push services (Google and Apple)"]
    MAIL["Email vendor"]
    STORES["App stores"]
    VAPT["VAPT firm"]
    STEW["Data steward (holds research linking key)"]
    STAT["Statistician"]

    EMP -->|"enrols, nominates account, uploads statements"| F101
    F101 -->|"payday nudge, progress, awards shown gross"| EMP
    EMP -->|"moves own money"| UPI
    UPI -->|"transfer to nominated account"| BANK
    BANK -->|"bank-generated statement PDF"| EMP
    HR -->|"views fixed suppressed report"| F101
    PAY -->|"downloads match file, uploads status"| F101
    PAY -->|"sets up beneficiary, approves run"| EBANK
    PAYROLL -->|"payslip line for TDS"| PAY
    EBANK -->|"bulk transfer with programme narration"| BANK
    F101 -->|"login codes"| SMS
    F101 -->|"generic notifications"| PUSH
    F101 -->|"emails without amounts"| MAIL
    STORES -->|"distribute app"| EMP
    VAPT -->|"tests release candidate"| F101
    HRSYS["Employer HR system"]
    HRSYS -->|"signed eligibility tokens or minimal eligibility file"| F101
    F101 -->|"pseudonymised research data"| STEW
    STEW -->|"controls linking key and workspace access"| F101
    STAT -->|"allocation sequence"| F101
    STAT -->|"approved analysis code, aggregate outputs only"| F101
    OPS -->|"review evidence, recovery, support"| F101
```

**Actors.** The five roles in plan v3 terms:

| Role | Who | What they do in the system |
|---|---|---|
| Employee | The participant, 18+, invited by their employer | Uses the mobile app: sign-up, consents, nomination, statements, nudges, progress, lessons, settings |
| Programme owner (HR) | Employer HR or benefits lead | Uses the employer portal to see the fixed suppressed report only; never sees who enrolled |
| Payroll approver | Employer payroll or finance (authorised payroll roles only) | Uses the employer portal to handle beneficiary set-up and deactivation tasks, generate and approve match files, upload status. Sees name, employee ID, award type, gross amount and beneficiary reference, and account number and IFSC once at set-up |
| Ops reviewer | Our trained staff, two named reviewers | Uses the ops console: verification queue, ledger and state view, eligibility, recovery checklist |
| Support | Our trained staff | Uses the ops console for support lookup; in-app tickets only, never by phone |

**External systems.** UPI apps and banks are outside our control (Android intent and iOS hand-off; see §5.2). The employer's bank portal holds the participant's account number and IFSC from beneficiary set-up onwards, which is why the deactivation duty exists (plan v3 §2d). SMS is used only for login codes, and push and email carry generic text with no amounts or names. The VAPT firm tests the frozen release candidate (plan v3 §1). The employer's HR system is the source of eligibility and legal name, through a per-person signed eligibility token or a minimal eligibility file (Proposed (not yet decided), G-L3 and the contract decide; see §4.1). The data steward holds the research linking key, so the research store cannot be relinked by our product team. Proposed (not yet decided): the steward is an independent named person at the reviewing institution, or the statistician, to be named at G-S. The statistician generates the allocation sequence before enrolment (plan v3 §2f) and runs the registered analysis inside the controlled research workspace (§3), where approved code runs on row-level pseudonymous data and only reviewed aggregate outputs leave.

---

## 3. Container view

Containers are separately runnable or separately stored pieces. The backend is one deployable, but it is shown with its three front doors.

```mermaid
flowchart TB
    subgraph CLIENTS["Clients"]
        APP["Mobile app (React Native or Flutter, native UPI module)"]
        PORTAL["Employer portal (server-rendered, MFA)"]
        CONSOLE["Ops console (server-rendered, MFA, access-logged)"]
    end

    subgraph BACKEND["Backend: modular monolith, managed containers, India region"]
        API["Public API for the app"]
        WEB["Portal and console web tier"]
        CORE["Domain modules"]
        JOBS["Job scheduler and workers"]
    end

    subgraph DATA["Data stores, India region"]
        PG[("Managed PostgreSQL: operational schema, ledger, PITR")]
        OBJ[("Encrypted object store: evidence, recovery forms")]
        TEST[("Separate tester bucket")]
        RES[("Research store: separate schema, pseudonymised")]
        WS["Controlled research workspace: approved code, aggregate outputs only"]
        ANL[("First-party product analytics events")]
        WAIT[("Consumer waiting list")]
        AUD[("Write-once audit store")]
        KMS["KMS: field keys, hash keys, ledger signing keys"]
        BAK[("Backups, 35 days, separate keys")]
    end

    subgraph EXT["External services"]
        SMS["SMS gateway"]
        PUSH["Push services"]
        MAIL["Email vendor"]
        CRASH["Crash reporting"]
        DESK["Helpdesk"]
    end

    APP -->|"TLS, device-bound session"| API
    PORTAL --> WEB
    CONSOLE --> WEB
    API --> CORE
    WEB --> CORE
    JOBS --> CORE
    CORE --> PG
    CORE --> OBJ
    CORE --> RES
    RES --> WS
    CORE --> ANL
    CORE --> WAIT
    CORE --> AUD
    CORE --> KMS
    PG --> BAK
    OBJ --> BAK
    RES --> BAK
    ANL --> BAK
    WAIT --> BAK
    CORE --> SMS
    CORE --> PUSH
    CORE --> MAIL
    APP --> CRASH
    CORE --> DESK
```

| Container | Responsibility | Plan v3 basis |
|---|---|---|
| Mobile app | All employee flows in §3: sign-up, consents, goal jars and declared allocation, nomination, statement upload, payday nudge, UPI hand-off, progress, lessons, settings. Local notifications for payday. On-device target arithmetic | §3, §4 |
| Employer portal | Two roles (payroll approver, programme owner), MFA, fixed suppressed report, beneficiary tasks with step-up disclosure, file generation and status upload | §3, §2d |
| Ops console | Verification queue, ledger and state view, eligibility, support lookup, recovery checklist; no-download evidence viewer | §3, §2d |
| Backend | Modular monolith in whichever language the team knows best | §4 |
| PostgreSQL | Operational data, unique keys on award liabilities, append-only signed ledger events, point-in-time recovery (§9) | §4 |
| Object store | Evidence and recovery forms with per-object encryption and lifecycle deletion | §2d, §4 |
| Tester bucket | G-V statements and harness logs, deleted 30 days after the G-V report | §2d |
| Research store | Separate schema, pseudonymised, no row-level download; linking key held by the data steward | §2d, §4 |
| Research workspace | Proposed (not yet decided): controlled environment where approved analysis code runs on row-level pseudonymous data; only reviewed aggregate outputs leave | Triage of §2f analysis needs |
| Product analytics | Proposed (not yet decided): first-party events in India, pseudonymous IDs, no amounts, names, goal names or arm; goal events carry the goal type only; 13 months; deleted with the account; no third-party analytics vendor in the MVP | §2d principle |
| Waiting list | Proposed (not yet decided): email or phone plus consent timestamp, India; deleted on request or 24 months after last contact | §3 item 1 |
| Audit store | Write-once, India, separate keys, at least 1 year | §2d |
| KMS | Field-encryption keys, keyed-hash keys for dedupe, signing keys | §2d, §4 |
| Backups | Coverage per store is in §9; 35 days, separate keys | §2d |

Research data sits in a separate schema with its own credentials and no row-level export, which satisfies both plan v3 §4 ("separate research schema") and §2d ("separate store"). Whether it should be a physically separate database is an open decision for G-L3.

---

## 4. Backend modules

The backend is split into eleven modules. The calculators are not a backend module: they run only in the app. Each owns its tables; other modules call it through an internal interface, never by reading its tables directly. This keeps a later split possible and makes the privacy wall checkable.

```mermaid
flowchart TB
    subgraph MONO["Backend modular monolith"]
        IDN["Identity and consents"]
        NOM["Nomination and binding"]
        EVD["Evidence"]
        LED["Ledger and high-water engine"]
        RND["Randomisation"]
        PRF["Payroll files"]
        RPT["Reporting with suppression"]
        NTF["Notifications and coach content"]
        GOL["Goals (user-declared, outside the award engine)"]
        GRW["Growth (lessons, unlock state, hold-back flag)"]
        AUDM["Audit"]
    end

    CALC["On-device calculators (inputs never sent)"]
    APIG["App API"] --> IDN
    APIG --> NOM
    APIG --> EVD
    APIG --> NTF
    APIG --> GOL
    APIG --> GRW
    GOL -->|"goal reached counts only"| RPT
    LED -->|"AB at last accepted cutoff"| GRW
    GOL -->|"Emergency-jar essential costs only"| GRW
    RND -->|"research participant until after T_3"| GRW
    NTF -->|"growth lesson content"| GRW
    WEBG["Portal and console"] --> EVD
    WEBG --> LED
    WEBG --> PRF
    WEBG --> RPT
    IDN --> NOM
    NOM --> EVD
    EVD --> RND
    EVD --> LED
    RND --> LED
    LED --> PRF
    PRF --> LED
    LED --> RPT
    IDN --> AUDM
    NOM --> AUDM
    EVD --> AUDM
    LED --> AUDM
    RND --> AUDM
    PRF --> AUDM
    RPT --> AUDM
```

### 4.1 Identity and consents

- Phone login with an auto-filled login code; 18+ check; work-email check; employer link and code; experience self-attestation (plan v3 §3).
- Four separate consents (terms, sponsorship sharing, research, notifications), each versioned, timestamped and withdrawable.
- Device binding and the recovery state machine: read-only for 72 hours on a new device, 7-day lock on account and VPA changes (plan v3 §2d). See [05-security-privacy.md](05-security-privacy.md).
- Staff and employer users with MFA and roles.
- **Eligibility (Proposed (not yet decided); G-L3 and the contract decide).** The employer issues a per-person signed eligibility token (single-use invite code) from its HR system, or uploads a minimal file of employee ID, work-email hash, legal name and a tenure-eligible flag. Either way each record carries provenance, an expiry, a leaver update and a retention rule. No full staff list ever reaches us. Leavers are notified by employer ID. Eligibility events carry only eligible or ineligible, with no reason detail.
- **Legal name source (Proposed (not yet decided); G-L3 decides).** The employer's eligibility record supplies the legal name used in the name match (§4.2). A self-entered name is never enough.
- Onboarding is resumable; baseline review may take up to 1 business day (Proposed (not yet decided)).
- Leaver handling: the employer link is removed 90 days after the last working day; the account continues free (plan v3 §2a). Leaving the employer is not withdrawal from the research.
- **Research withdrawal** follows one rule (Proposed default; the ethics committee and G-L3 decide; uncertain), set out in [05-security-privacy.md](05-security-privacy.md) §11.2. In short: withdrawal stops future collection and use; the arm A participation payment is due at T_3 only to participants still randomised and not withdrawn; leavers who haven't withdrawn are paid in final settlement.

### 4.2 Nomination and binding

- One nominated savings account per participant, in their own name, not the salary account, checked by name match (plan v3 §2a, §3). Proposed (not yet decided): the account holder name on the bank-generated statement must match the legal name from the employer's eligibility record after normalisation (case, initials, spacing, salutations); a mismatch goes to manual review with a documented reason.
- Each verified account is an **account segment** with a start and end date, so the account-change rule (frozen old AB, transfers in from the old account) can be computed from records rather than inferred.
- One participant per account, enforced by a keyed hash of account number and IFSC (plan v3 §2b).
- Destination binding: build the UPI destination from verified account and IFSC details where the user's UPI app supports it; accept a VPA only if the G-V harness approves a binding method (plan v3 §2b) **[assumption — verify]**.
- Account change: restarts verification and starts a 7-day hold; creates beneficiary deactivation and set-up tasks for the employer. The state-by-state payout policy (Proposed (not yet decided), pending G-L2 and G-L3) is in [05-security-privacy.md](05-security-privacy.md) §7.1.
- Beneficiary task tracking for P-Bank: deactivation within 30 days of programme exit or account change, with confirmation (plan v3 §2d).
- **Beneficiary disclosure (Proposed (not yet decided); G-L3 and the contract decide).** Account number and IFSC are shown only inside an MFA-authenticated payroll session, with step-up authentication. They are shown once, expire after 48 hours, never appear in URL parameters, are never cached (no-store), and every view is audit-logged. Never by email.

### 4.3 Evidence

- Guided statement upload with metadata stripped; storage in the encrypted object store.
- Review queue for Ops reviewers, blind to arm labels; second reviewer for flagged items; monthly seeded submissions in Phase 2 (plan v3 §2b).
- Global duplicate detection: file hashes, image fingerprints, keyed hashes of transaction references.
- Extracted values only: closing balance at the cutoff, identified employer credits, date range, masked account match. Counterparty names are never extracted, and the viewer masks them where the format allows.
- Retention: images kept until 90 days after the cycle's payment or the research data lock, whichever is later; extracted values and keyed hashes stay with the ledger (plan v3 §2b).
- No OCR or statement parsing in the MVP; extraction is manual entry by the reviewer (plan v3 §3).

### 4.4 Ledger and high-water engine

- Computes AB (adjusted balance) and the high-water mark H per participant and cycle, then G_k, Match_k = min(cap, 50% × max(0, G_k)), and H_k = max(H_{k−1}, AB at T_k) (plan v3 §2b).
- H is the highest adjusted balance observed at an accepted cutoff within the current programme year, including growth above the cap. At each programme-year renewal, H resets to the adjusted balance at the previous programme year's last accepted cutoff (plan v3 §2b, multi-goal amendment), so someone who spent a goal's money can earn again on new saving. The new year's first cutoff then earns a match as normal on growth since that last accepted cutoff. The 3-cycle pilot sits inside one programme year and is unaffected. The engine works on the whole account; goal allocations never enter it. G_k is reserved for AB(T_k) − H_{k−1}; analytics uses ΔAB for change since the previous cycle.
- Handles late evidence, employer-credit reversals, tax withholding and account change exactly as in the plan's worked examples, using explicit records: `EmployerCredit` (amount, narration, reversal link), `OwnAccountTransferIn` and `AccountSegment`.
- **Award liability.** Each award (match, starter, participation payment) is one immutable `AwardLiability` per participant, cycle and award type. Participation-payment eligibility is configurable per arm: arm A only is the default pending G-S and final registration; all arms is the alternative.
- **Payout attempts.** Each attempt to pay a liability is a separate `PayoutAttempt`, linked to a `PayrollFileLine`. A retry after `failed_retry_due` is a new attempt in a new file, not a new liability.
- **State as a projection.** The plan v3 §2a states are a derived projection over append-only signed events; there is no mutable state column. Only the two bank-driven exits from terminal states exist: `credited` → `failed_retry_due` (bank return after credit) and `credited` → `recovered` (overpayment recovered under G-L2), each logged with the bank reference. No other terminal state ever changes.
- **Reconciliation.** The per-file invariant counts payout attempts in that file, including `in_file` (plan v3 §2a as amended). The per-participant invariant counts liabilities, so one liability is never counted twice across retry files. Any gap blocks the next file.
- The full state machine, invariants and worked examples live in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

### 4.5 Randomisation

- Holds the statistician's pre-generated permuted blocks of 5 and 10 within each stratum (employer by four take-home pay bands), A:B:C = 2:2:1 (plan v3 §2f).
- Concealed allocation: the assignment is revealed only after baseline evidence is accepted, and every reveal is logged.
- No staff role can read unrevealed allocations. Detail of the design is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

### 4.6 Payroll files

- Generates the monthly match file on demand: employee ID, name, cycle, award type, gross amount, beneficiary reference. No account numbers in monthly files under P-Bank (plan v3 §2d).
- One-time, watermarked download link, valid 48 hours, once per approver. Never sent by email.
- **Idempotency.** Unique keys for file generation (employer + run + version), file line (liability + attempt), status-file hash and bank reference. Only one active immutable file version per employer and run. Replaying a status file is a no-op.
- Parses uploaded status files, posts events to the ledger, then deletes the uploaded file (its hash is kept for idempotency).
- Records the approver's confirmation that the previous run's files were deleted.
- Fixed narration: programme code plus cycle, so employer credits are identifiable on statements (plan v3 §2a).

### 4.7 Reporting with suppression

- A **fixed report schema**, defined before build; there are no ad-hoc queries. Final controls are a G-L3 requirement, not optional:
  - fixed cohorts (enrolment wave) and monthly time buckets;
  - counts only; no rupee totals per employer below programme level, and the programme-level award total is shown only to the Payroll approver;
  - goals: at most a suppressed count of goals reached; never goal names, and never goal types per person;
  - a minimum cell of 25 plus complementary suppression;
  - no ad-hoc filters and no overlapping cuts;
  - month-on-month differencing protection: a change smaller than 25 between periods is suppressed, or the series is reported with lag;
  - automated derivability tests in CI.
- Pay-band results are pooled across employers (plan v3 §2f).
- Monthly access report to each employer about its own access (plan v3 §2d).
- Phase 2 reports may be produced as PDFs by staff (plan v3 §3), but the numbers still come from this module so that suppression applies.

### 4.8 Notifications and coach content

- Payday nudge as a local notification with no amount on the lock screen; at most 3 nudges a week; quiet hours, with times to be decided (plan v3 §3).
- Payday P_k comes only from the employer's pay calendar; the user cannot change it. The user's reminder preference (day and time) only schedules the reminder (plan v3 §3 item 2, as amended).
- Push and email with generic text only; SMS only for login codes (plan v3 §2d). No goal name or amount ever appears on the lock screen or in push, email or SMS.
- A locked copy library of scripted flows and 8–12 lessons in English and Hinglish, each reviewed and dated, signed off by counsel (plan v3 §1, §3).

### 4.9 Goals

All of this module is **Proposed (not yet decided)** in its detail; the rules come from the plan v3 multi-goal amendment and §3 item 2.
- **Goal jars.** An Emergency jar is created by default. The user can add any cash savings goal they name, with a target amount and an optional date. Goal types are `emergency` or `custom`. Investment, insurance and loan goals are not offered (red in the plan v3 §2c matrix, "Goal types" row).
- **Allocation.** The user declares how the nominated account's balance is split across goals; anything not allocated is shown as "unallocated". The allocation is never verified and **never feeds the award engine**. The ledger reads account-level AB and H only; the Goals module has no interface into it, and the match is never split by goal.
- **Coach suggestion.** The coach suggests a 1-month emergency buffer before other goals. It's a suggestion and never blocks a goal.
- **Goal reached.** When the user marks a goal as reached (for example after buying the phone), the app celebrates it. This is user-declared, never questioned, and never claws back a match. The balance drop is a withdrawal like any other: it never lowers H within the programme year.
- **Privacy.** Goal names are free text written by the user and are personal data. They are kept out of analytics, never sent to the employer, never sent to any model, never shown on the lock screen, and deleted with the account. Analytics events carry the goal type only (`goal_created`, `goal_reached`, `goal_archived`), with no names and no amounts. Employer reports may show counts of goals reached only as suppressed totals under the fixed schema (§4.7).
- **Research.** The primary outcome stays total AB growth in the nominated account (plan v3 §2f). Goal-level data is exploratory only.
- **Goal timelines and on-track view (MVP; plan v3 §3 item 2, vision amendment).** Each goal may have a target date. The app shows "on track", "behind" or "ahead", worked out from the user's own recent saving: the amount still needed (target minus the goal's declared allocation) against the user's recent saving rate projected to the target date. This is arithmetic on the user's own inputs (green in the §2c matrix). It shows in the app only, never as an alert or notification, and never feeds the award engine. The exact window for "recent saving" (for example the change in verified AB over the last accepted cutoffs, or the user's plan amount when there is too little history) is Proposed (not yet decided).

### 4.10 Growth

The rules come from the plan v3 growing-money amendment, the §2c "Growing money" row and §3 items 8, 8a and 8b. Details are **Proposed (not yet decided)**.
- **Growth lessons.** Served from the locked copy library (§4.8), like other lessons: inflation, interest, compounding, FDs and RDs, mutual funds and SIPs, risk and time horizon, and how to check that a platform or adviser is SEBI-registered. They are factual, dated and counsel-reviewed, and name no product, fund, bank or platform. Where returns appear, the copy says "past returns don't guarantee future returns" and "check the platform is SEBI-registered". There are no return promises and never "you should invest" or "best fund".
- **Calculators run on the device only.** There are three: what inflation does to a sum; compounding and SIP growth; how much a goal needs by its date. The user enters the rates, and any example rate is labelled as an illustration, not a forecast. **Calculator inputs and results are never sent to the backend**; analytics records only `calculator_used` with the calculator type.
- **Ready-to-grow unlock (Proposed (not yet decided); the product founder and G-L1 decide).** Derived on the server from the latest verified account adjusted balance, that is AB at the last accepted cutoff. It unlocks when that balance covers 1 month of the Emergency jar's essential costs (from the jar's presets). It is never derived from goal allocations: those are user-declared and never verified, so they never gate anything. The checklist covers buffer in place, goals funded, risk understood, and choosing a regulated platform yourself. There are no links, referrals or platform names.
- **Pilot hold-back.** Each participant carries a hold-back flag. For research participants it is set at randomisation and cleared after T_3; while it is set, no ready-to-grow prompt or unlock is shown. Every arm gets the lessons and calculators equally. The registration discloses this, and the statistician confirms it at G-S.
- **Read-only ledger link.** The Growth module reads only the participant's AB at the last accepted cutoff, for the unlock, and never writes to the ledger. Investing is outside the match, and external holdings are never tracked.
- **Analytics.** `growth_lesson_completed`, `calculator_used` (type only), `ready_to_grow_unlocked` and `ready_to_grow_viewed`, with no amounts or rates.

### 4.11 Audit

- Receives events from every module; writes them to write-once storage with the fields in plan v3 §2d, including the hash of the previous event so the chain can be checked.
- No direct identifiers in events. The audit-log specification is in [05-security-privacy.md](05-security-privacy.md).

---

## 5. Logical data model

The model below is **Proposed (not yet decided)** in its fields. The constraints marked "plan" are fixed by plan v3: at most one award per employee, cycle and award type; append-only signed ledger entries; one participant per account hash; versioned rules. The split between an immutable liability and its payout attempts, the derived state projection and the idempotency keys are Proposed; [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md) uses the same model.

```mermaid
erDiagram
    EMPLOYER ||--o{ PROGRAMME : "runs"
    PROGRAMME ||--o{ RULEVERSION : "versions"
    PROGRAMME ||--o{ CYCLE : "schedules"
    PROGRAMME ||--o{ ELIGIBILITYRECORD : "issues"
    ELIGIBILITYRECORD ||--o| EMPLOYEE : "admits"
    PROGRAMME ||--o{ EMPLOYEE : "enrols"
    EMPLOYER ||--o{ EMPLOYERUSER : "has"
    EMPLOYEE ||--o{ CONSENT : "gives"
    EMPLOYEE ||--o{ DEVICE : "binds"
    EMPLOYEE ||--o{ NOMINATEDACCOUNT : "nominates"
    NOMINATEDACCOUNT ||--o{ ACCOUNTSEGMENT : "active during"
    NOMINATEDACCOUNT ||--o{ BENEFICIARYTASK : "requires"
    EMPLOYEE ||--o| ALLOCATION : "receives"
    EMPLOYEE ||--o{ EVIDENCE : "submits"
    CYCLE ||--o{ EVIDENCE : "covers"
    ACCOUNTSEGMENT ||--o{ EVIDENCE : "evidences"
    EVIDENCE ||--o{ EMPLOYERCREDIT : "identifies"
    EMPLOYERCREDIT |o--o| EMPLOYERCREDIT : "reverses"
    EVIDENCE ||--o{ OWNACCOUNTTRANSFERIN : "identifies"
    EMPLOYEE ||--o{ HIGHWATERSTATE : "tracks"
    EMPLOYEE ||--o{ GOAL : "names"
    GOAL ||--o{ GOALALLOCATION : "declared share"
    CYCLE ||--o{ HIGHWATERSTATE : "at"
    EMPLOYEE ||--o{ AWARDLIABILITY : "earns"
    CYCLE ||--o{ AWARDLIABILITY : "dated to"
    RULEVERSION ||--o{ AWARDLIABILITY : "computed under"
    AWARDLIABILITY ||--o{ LEDGEREVENT : "has events"
    AWARDLIABILITY ||--o{ PAYOUTATTEMPT : "paid by"
    PAYOUTATTEMPT ||--|| PAYROLLFILELINE : "carried in"
    PAYROLLFILE ||--o{ PAYROLLFILELINE : "contains"
    PROGRAMME ||--o{ PAYROLLFILE : "produces"
    PAYROLLFILE ||--o{ STATUSUPLOAD : "answered by"
    PAYOUTATTEMPT ||--o{ LEDGEREVENT : "has events"
    EMPLOYER ||--o{ AUDITEVENT : "scopes"

    EMPLOYER {
        uuid employer_id PK
        string legal_name
        string programme_code
        string status
    }
    PROGRAMME {
        uuid programme_id PK
        uuid employer_id FK
        string route
        string pay_calendar
        bool randomised
    }
    ELIGIBILITYRECORD {
        uuid eligibility_id PK
        uuid programme_id FK
        string employer_employee_id
        string work_email_hash
        string legal_name_enc
        bool tenure_eligible
        string token_hash UK
        string provenance
        timestamp expires_at
        timestamp leaver_at
        timestamp delete_after
    }
    RULEVERSION {
        uuid rule_version_id PK
        uuid programme_id FK
        decimal match_rate
        decimal cap_per_cycle
        decimal starter_amount
        decimal participation_amount
        string participation_arms
        timestamp effective_from
    }
    CYCLE {
        uuid cycle_id PK
        uuid programme_id FK
        int cycle_number
        timestamp payday
        timestamp cutoff_t
        timestamp payroll_input_cutoff
        string status
    }
    EMPLOYEE {
        uuid employee_pid PK
        uuid programme_id FK
        string employer_employee_id
        string phone_hash
        string work_email_hash
        string pay_band
        bool experience_attested
        string reminder_pref
        string research_status
        string status
        timestamp last_working_day
    }
    EMPLOYERUSER {
        uuid employer_user_id PK
        uuid employer_id FK
        string role
        bool mfa_enrolled
    }
    CONSENT {
        uuid consent_id PK
        uuid employee_pid FK
        string consent_type
        string text_version
        timestamp given_at
        timestamp withdrawn_at
    }
    DEVICE {
        uuid device_id PK
        uuid employee_pid FK
        string public_key
        timestamp bound_at
        timestamp read_only_until
    }
    NOMINATEDACCOUNT {
        uuid account_id PK
        uuid employee_pid FK
        string account_hash UK
        string masked_number
        string ifsc_enc
        string number_enc
        string name_match_result
        string binding_method
        timestamp verified_at
        timestamp hold_until
        bool takeover_flag
    }
    ACCOUNTSEGMENT {
        uuid segment_id PK
        uuid account_id FK
        timestamp starts_at
        timestamp ends_at
        decimal baseline_balance
        decimal frozen_adjusted_balance
    }
    EMPLOYERCREDIT {
        uuid credit_id PK
        uuid evidence_id FK
        string bank_ref_hash
        string narration
        decimal amount
        timestamp posted_on
        uuid reverses_credit_id
    }
    OWNACCOUNTTRANSFERIN {
        uuid transfer_id PK
        uuid evidence_id FK
        uuid from_segment_id
        string bank_ref_hash
        decimal amount
        timestamp posted_on
    }
    BENEFICIARYTASK {
        uuid task_id PK
        uuid account_id FK
        string task_type
        string status
        timestamp due_at
        timestamp confirmed_at
    }
    ALLOCATION {
        uuid allocation_id PK
        uuid employee_pid FK
        string stratum
        string arm
        timestamp revealed_at
    }
    EVIDENCE {
        uuid evidence_id PK
        uuid employee_pid FK
        uuid cycle_id FK
        uuid segment_id FK
        string object_ref
        string file_hash
        decimal closing_balance
        string review_status
        bool flagged
        timestamp delete_after
    }
    HIGHWATERSTATE {
        uuid hw_id PK
        uuid employee_pid FK
        uuid cycle_id FK
        int programme_year
        decimal adjusted_balance
        decimal high_water_mark
        decimal growth
        bool is_year_reset
    }
    GOAL {
        uuid goal_id PK
        uuid employee_pid FK
        string name_enc
        string goal_type
        decimal target_amount
        timestamp target_date
        string status
        timestamp created_at
        timestamp reached_at
        timestamp archived_at
    }
    GOALALLOCATION {
        uuid allocation_entry_id PK
        uuid goal_id FK
        uuid employee_pid FK
        decimal declared_amount
        timestamp declared_at
    }
    AWARDLIABILITY {
        uuid liability_id PK
        uuid employee_pid FK
        uuid cycle_id FK
        string award_type
        uuid rule_version_id FK
        decimal gross_amount
        uuid supersedes_liability_id
        string liability_key UK
        timestamp created_at
    }
    PAYOUTATTEMPT {
        uuid attempt_id PK
        uuid liability_id FK
        int attempt_number
        uuid segment_id FK
        string bank_ref UK
        timestamp created_at
    }
    LEDGEREVENT {
        uuid event_id PK
        uuid liability_id FK
        uuid attempt_id FK
        string event_type
        string to_state
        decimal signed_amount
        string reason_code
        string source_key UK
        string signature
        timestamp posted_at
    }
    PAYROLLFILE {
        uuid file_id PK
        uuid programme_id FK
        int run_number
        int version
        string generation_key UK
        string file_hash
        decimal file_total
        bool active
        timestamp generated_at
    }
    PAYROLLFILELINE {
        uuid file_line_id PK
        uuid file_id FK
        uuid attempt_id FK
        string line_key UK
        string beneficiary_ref
        decimal gross_amount
    }
    STATUSUPLOAD {
        uuid upload_id PK
        uuid file_id FK
        string status_file_hash UK
        timestamp received_at
        timestamp parsed_at
    }
    AUDITEVENT {
        uuid event_id PK
        timestamp utc_time
        string actor_pid
        string actor_role
        string action
        string object_type
        string object_pid
        uuid employer_id FK
        string result
        string request_id
        string prev_hash
    }
```

**Notes on the model.**
- **Award liability (plan rule, Proposed fields).** AWARDLIABILITY is immutable: one per participant, cycle and award type (`liability_key`), so a duplicate can't be created (plan v3 §2a). A correction creates a new liability that references the original through `supersedes_liability_id`, and a negative ledger event zeroes the original; the original is never edited.
- **State is a derived projection.** No table stores a mutable state. The current state of a liability (the plan v3 §2a list) is computed from its append-only, signed LEDGEREVENT rows; a read model may cache it, but the events are the record.
- **Payout attempts.** A liability can have several PAYOUTATTEMPT rows (first attempt, retry after `failed_retry_due`, payment to an alternate account), each carried in exactly one PAYROLLFILELINE. The per-file invariant counts attempts in that file; the per-participant invariant counts liabilities, so a retried liability is counted once.
- **Idempotency keys.** `generation_key` = employer + run + version, with only one `active` file version per employer and run; `line_key` = liability + attempt; `status_file_hash` on STATUSUPLOAD; `bank_ref` on PAYOUTATTEMPT; `source_key` on LEDGEREVENT ties each event to the upload or action that caused it, so replaying a status file is a no-op.
- **Supporting records.** ACCOUNTSEGMENT records which nominated account was active when, with its baseline and frozen AB. EMPLOYERCREDIT records each programme-narration credit and its reversal link. OWNACCOUNTTRANSFERIN records transfers from a former nominated account. Together they let the engine compute AB for the plan's account-change and reversal examples.
- **Goals (Proposed).** GOAL holds a user-named cash savings goal: type `emergency` or `custom`, target, optional date, status (active, reached or archived) and timestamps. The name is field-encrypted free text. GOALALLOCATION records user-declared amounts per goal; unallocated money is the account balance minus the latest declared amounts. There is deliberately no relationship from GOAL or GOALALLOCATION to HIGHWATERSTATE or AWARDLIABILITY: allocation never feeds the award engine.
- **Programme year on H (Proposed field, plan rule).** HIGHWATERSTATE.programme_year scopes H. At renewal, a reset row opens the new programme year with H set to the AB at the previous year's last accepted cutoff; that row is marked `is_year_reset`. The new year's first cutoff is computed normally against it, so G_1 = AB at that cutoff minus the reset H (plan v3 §2b).
- **Pay calendar versus reminder.** PROGRAMME.pay_calendar (P_k, C_k) alone defines payday, cutoffs, files and research windows. EMPLOYEE.reminder_pref (day and time) only schedules reminders (plan v3 §3 item 2, as amended).
- **Participation arms.** RULEVERSION.participation_arms is configurable: arm A only (default pending G-S and final registration) or all arms.
- **Account hash (plan).** NOMINATEDACCOUNT.account_hash is a keyed hash of account number and IFSC with its key in the KMS, unique across all employers.
- **Encrypted fields.** Account number and IFSC are field-encrypted. They leave our system only once, at beneficiary set-up inside an MFA and step-up authenticated payroll session (§4.2).
- **Eligibility record.** ELIGIBILITYRECORD holds the minimum the employer supplies (Proposed, G-L3 and contract decide): employee ID, work-email hash, legal name, tenure-eligible flag, provenance, expiry and leaver date. No full staff list is held.
- **Research store** holds pseudonymised copies of outcome fields keyed by a research ID; the mapping is held by the data steward. It is not drawn here.
- **Route field.** PROGRAMME.route allows P-Bank, P-Slip and P-Provider so that the schema doesn't need to change later, but the efficacy build implements P-Bank only. P-Slip and P-Provider are out of scope for the efficacy build (plan v3 §3).

---

## 6. Proposed API surface

All endpoints below are **Proposed (not yet decided)**. They show resource groups and the main operations, not final paths. The app API is JSON over TLS with device-bound sessions. The portal and console are server-rendered, so most of their "endpoints" are pages and form posts behind MFA.

| Group | Key operations (Proposed) | Caller | Notes |
|---|---|---|---|
| Auth | `POST /auth/code` (request login code), `POST /auth/verify`, `POST /devices/bind`, `POST /recovery/requests` | App, web recovery form | Rate-limited; never asks for PIN or password |
| Enrolment | `POST /invites/redeem` (signed eligibility token in the body), `POST /enrolment` (18+, work email, attestation), `GET /enrolment/eligibility` | App | Eligible or ineligible only, no reason detail; ineligible invitees get a decline and waiting-list option |
| Waiting list | `POST /waitlist` (email or phone, consent), `DELETE /waitlist/me` | App | Deleted on request or 24 months after last contact |
| Consents | `GET /consents`, `POST /consents/{type}`, `DELETE /consents/{type}` | App | Four separate types; each version stored; research withdrawal follows §4.1 |
| Plan | `PUT /plan` (amount preset), `PUT /reminder-pref` (day and time), `GET /pay-calendar` (read-only P_k) | App | The user can't change payday |
| Growth | `GET /growth/lessons`, `POST /growth/lessons/{id}/complete`, `GET /growth/ready` (unlock state from AB at the last accepted cutoff against 1 month of Emergency-jar essential costs, never from allocations; checklist; hidden while the pilot hold-back is set), `POST /growth/ready/viewed` | App | No calculator endpoint exists: calculators run on the device and their inputs are never sent; no links or platform names in any response |
| Goals | `GET /goals`, `POST /goals` (name, type, target, optional date), `PATCH /goals/{id}` (rename, target, date), `POST /goals/{id}/reached`, `POST /goals/{id}/archive`, `PUT /goals/allocations` (declared amounts per goal) | App | Emergency jar created by default; cash goals only; Emergency targets for 1 and 3 months computed on the device; allocation is never read by the ledger; goal names never go to analytics, the employer or any model |
| Nomination | `POST /accounts`, `POST /accounts/{id}/binding`, `POST /accounts/{id}/change` | App | Change starts a 7-day hold |
| Evidence | `POST /evidence/uploads` (signed upload), `GET /evidence/status` | App | Metadata stripped before upload |
| Progress | `GET /progress`, `GET /awards` (gross amounts, pay dates, expected net only if payroll supplied it) | App | Arms B and C see awards; arm A sees participation-payment status |
| Nudges | `POST /nudges/{id}/outcome` (Done, It failed, Later) | App | Self-reported; not evidence |
| Privacy | `POST /me/data-export`, `POST /me/deletion` | App | Logged as audit events |
| Support | `POST /tickets`, `GET /tickets` | App | In-app only; no evidence images in tickets |
| Ops review | Queue, item view (no-download viewer), accept, reject, flag, second review | Console | Blind to arm |
| Ops ledger | Liability view, projected state and event history, attempts per liability, hold and release with reason code, correction (negative event plus superseding liability) | Console (ledger role) | Corrections only by posting events; award-derived data never on reviewer dashboards |
| Ops recovery | Scripted checklist steps, takeover flag | Console | Every step logged |
| Portal eligibility | Issue signed eligibility tokens or upload minimal eligibility file; leaver updates by employee ID | Portal or HR system integration point | Proposed; G-L3 and contract decide |
| Portal beneficiary | Task list, reveal account details (step-up, once, no-store, nothing in the URL), confirm set-up, confirm deactivation, pull-line requests on account change | Portal (Payroll approver) | Every view audit-logged |
| Portal files | Generate file (idempotent on employer + run + version), one-time download, approve, upload status (idempotent on file hash), confirm prior deletion | Portal (Payroll approver) | 48-hour link, watermarked |
| Portal reports | Fixed suppressed report, monthly access report | Portal (Programme owner; programme-level award total to Payroll approver only) | Fixed schema, §4.7 |

A webhook interface for P-Provider (idempotency key of file ID plus line ID, plan v3 §2a) is out of the MVP.

---

## 7. Monthly award computation and file generation

The sequence below shows one cycle k under P-Bank, using the timings in plan v3 §2a: cutoff T_k = P_k + 7 days, evidence due T_k + 5, review and award by T_k + 10, file approved before C_{k+1}, paid at P_{k+1}, status and reconciliation by P_{k+1} + 3 business days. State names follow plan v3 §2a; the full state machine is in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

```mermaid
sequenceDiagram
    autonumber
    participant SCH as Job scheduler
    participant APP as Mobile app
    participant EVD as Evidence module
    participant OPR as Ops reviewer
    participant LED as Ledger and high-water engine
    participant PRF as Payroll files module
    participant PAY as Payroll approver
    participant EB as Employer bank
    participant AUD as Audit store

    SCH->>APP: At T_k send generic statement reminder
    APP->>EVD: Upload bank statement covering T_k
    EVD->>EVD: Dedupe by file hash and keyed transaction hashes
    EVD->>OPR: Queue item, arm hidden
    OPR->>EVD: Accept closing balance, record EmployerCredit and OwnAccountTransferIn rows
    EVD->>AUD: Evidence accepted event
    SCH->>LED: By T_k plus 10 run award computation
    LED->>LED: AB from AccountSegment balances minus credits, G_k = AB minus H
    LED->>LED: Match = min of cap and half of G_k, H = max of H and AB
    LED->>LED: Create AwardLiability once per participant, cycle and award type
    alt Flag, leaver check or account-change hold
        LED->>LED: Append event, projected state held with reason code
    else Clear
        LED->>LED: Append events, projected state computed then awarded
    end
    LED->>AUD: Award computation event
    LED->>LED: Check reconciliation invariants
    alt Any gap
        LED-->>PRF: Block file generation and alert
    else No gap
        PAY->>PRF: Generate file for run, key employer plus run plus version
        alt Active version already exists for this run
            PRF-->>PAY: Return the existing immutable version
        else New run
            PRF->>LED: Create PayoutAttempt per liability, one PayrollFileLine each
            PRF->>LED: Append in_file events with file ID and hash
        end
        PRF-->>PAY: One-time watermarked link, valid 48 hours
        PAY->>PRF: Approve before C_k plus 1 and confirm prior file deleted
        PRF->>LED: Append approved events
        PRF->>AUD: File generated, downloaded and approved events
    end
    PAY->>EB: Run bulk transfer with programme narration
    EB-->>PAY: Bank status and references
    PAY->>PRF: Upload status file by P_k plus 1 plus 3 business days
    alt Status file hash already seen
        PRF-->>PAY: No-op, already applied
    else New status file
        PRF->>LED: Append attempt events keyed by bank reference
        PRF->>PRF: Keep hash, delete uploaded status file
    end
    LED->>LED: Reconcile per line, per file by attempts, per participant by liabilities
    LED->>AUD: State change events
    Note over LED,PRF: All states reconciled, next file unblocked
```

If the file misses C_{k+1}, it rolls to the next run and pays at P_{k+2}; the award stays dated to cycle k. A return moves the attempt's liability to `failed_retry_due`; the retry is a new PayoutAttempt in the next run's file, not a new liability. Late evidence is accepted until T_{k+1}, paid a cycle later and flagged (plan v3 §2a).

---

## 8. Background jobs

All schedules are **Proposed (not yet decided)** unless the plan fixes the deadline they serve.

| Job | Trigger | What it does | Plan basis |
|---|---|---|---|
| Cycle calendar | Onboarding of each employer | Creates cycles from the employer's pay calendar (P_k, C_k), computes T_k and deadlines; user reminder preferences never change these | §2a event timing; §3 item 2 |
| Payday nudge scheduling | Daily | Schedules local notifications from the employer's P_k, at the user's reminder preference (day and time); enforces 3-a-week cap and quiet hours (times to be decided) | §3 |
| Evidence reminders | At T_k and before T_k + 5 | Generic push or email, no amounts | §2a, §2d |
| Award computation | By T_k + 10, after review | Runs the high-water engine for each participant with accepted evidence | §2a, §2b |
| Reconciliation | After every status upload, nightly, and after any restore | Checks per-line, per-file (by payout attempt, including `in_file`) and per-participant (by liability) invariants; any gap blocks the next file and raises an alert. After a restore, file generation stays blocked until reconciliation against the employer's status records and bank references passes | §2a |
| Retry handling | After status upload | Appends `failed_retry_due` for returned attempts (including a bank return after `credited`); the next run creates a new PayoutAttempt for the same liability; a second failure appends `alt_account_required` | §2a |
| Annual H reset | At each programme-year renewal | Sets H for the new programme year to the AB at the last accepted cutoff of the year just ended, writing a reset row with the new `programme_year` and `is_year_reset`; the new year's first cutoff then earns as normal on growth since then; never runs inside the 3-cycle pilot | §2b (multi-goal amendment) |
| Hold release | Hourly | Ends 7-day account-change holds and 72-hour read-only windows when due; held liabilities are then paid to the new verified account (Proposed account-change policy, 05 §7.1) | §2d |
| Beneficiary deactivation tracker | Daily | Chases employer confirmation within 30 days of exit or account change | §2d |
| Leaver processing | On leaver update by employee ID | Stops new awards for cycles after the last working day; routes earned amounts and any participation payment due to final settlement; removes employer link at 90 days; does not change research status | §2a |
| Evidence and recovery-form retention | Daily | Deletes evidence images after 90 days from payment or research lock, whichever is later; recovery forms 30 days after recovery closes | §2b, §2d |
| Tester-data retention | Once, after the G-V report | Deletes raw tester statements within 30 days | §2d |
| Account erasure | On deletion request | Erases account data, including goals, goal names and allocations, within 30 days; records the deletion in the deletion log replayed on restore | §2d |
| Employer access report | Monthly | Produces each employer's own access report from audit events | §2d |
| Research export | At defined points | Writes pseudonymised outcome data to the research store; skips participants who withdrew from research | §2d, §2f |
| Research withdrawal | On withdrawal of research consent | Stops future collection; deletes prior data and has the steward destroy the link unless consent and ethics approval allow retention (Proposed default, uncertain) | Triage #11 |
| Growth hold-back release | After T_3 for each research participant | Clears the ready-to-grow hold-back flag; the unlock then follows the verified-AB rule (AB at the last accepted cutoff covers 1 month of Emergency-jar essential costs) | Growing-money amendment |
| Participation payment due | At T_3 | Creates the participation-payment liability for eligible arms (arm A by default) for participants still randomised and not withdrawn | §2f |
| Eligibility record expiry | Daily | Deletes expired or used eligibility records per the agreed retention rule | Proposed |
| Analytics and waiting-list retention | Daily | Deletes analytics events after 13 months or with the account; waiting-list entries on request or 24 months after last contact | Proposed |
| Backup and restore test | Daily backups; restore test on a schedule | 35-day retention; restore replays the deletion log before going live | §2d, §4 |

---

## 9. Deployment and environments

Plan v3 §4 says: managed containers in an Indian cloud region, with hosting, KMS, backups and a restore test as an infra package in weeks 1–3 and 10 of Phase 1. Provider, service names and topology below are **Proposed (not yet decided)**.

```mermaid
flowchart TB
    subgraph DEV["Developer and CI"]
        REPO["Source repository"]
        CI["CI: tests, dependency scan, static analysis"]
        REG["Container registry"]
    end

    subgraph REGION["Indian cloud region"]
        subgraph NET["Private network"]
            LB["Load balancer and TLS"]
            C1["App API containers"]
            C2["Portal and console containers"]
            C3["Worker containers"]
        end
        PG[("Managed PostgreSQL, synchronous replica, PITR")]
        OBJ[("Object store with lifecycle rules")]
        TB[("Tester bucket")]
        RS[("Research schema and workspace")]
        AN[("Analytics events and waiting list")]
        WORM[("Write-once audit storage")]
        KMS["KMS"]
        BK[("Backups, separate keys")]
        MON["Logs and metrics, pseudonymous"]
    end

    subgraph OUT["Outside our region"]
        PUSHS["Push services"]
        STORE["App stores"]
    end

    REPO --> CI --> REG --> C1
    REG --> C2
    REG --> C3
    LB --> C1
    LB --> C2
    C1 --> PG
    C2 --> PG
    C3 --> PG
    C1 --> OBJ
    C2 --> OBJ
    C3 --> RS
    C1 --> AN
    C1 --> WORM
    C2 --> WORM
    C3 --> WORM
    C1 --> KMS
    C3 --> KMS
    PG --> BK
    OBJ --> BK
    RS --> BK
    AN --> BK
    C1 --> MON
    C2 --> MON
    C3 --> MON
    C3 --> PUSHS
    REG -.->|"mobile build"| STORE
```

**Environments (Proposed).**

| Environment | Data | Purpose |
|---|---|---|
| Local and CI | Synthetic only | Unit and integration tests, including every high-water worked example from plan v3 §2b |
| Staging | Fake data only | Acceptance testing of §3 flows, payroll dry runs per employer with fake data (plan v3 §1), VAPT target |
| Production | Real participants | Pilot; no participant enrolled until the pre-enrolment gate is passed |
| Tester environment | G-V tester panel data only | Separate bucket, separate access; exists only in Phase 0 under the tester protocol |

**Release flow.** The build is 14 weeks: 10 build weeks, then 2 weeks of final VAPT on the frozen release candidate, then 2 weeks of remediation and retest with no new features. Store submission happens only after the retest passes (weeks 15–16). Store review, final ethics approval and the payroll dry runs depend on vendors and run in about weeks 14–16 (plan v3 §1, as amended). A redesign of authentication, recovery or the ledger triggers a second retest before submission. Production enrolment waits for the full Phase 1 exit: acceptance tests, no open high or critical VAPT finding after retest, counsel-approved copy, payroll dry runs, ethics approval with public pre-registration, store approval, and rehearsed runbooks.

**Restore safety.** A tested restore is required (plan v3 §4). Any restore replays the deletion log before the system goes live (plan v3 §2d). Because the system issues payment instructions, a restore must never lose an approved file or a received status and then regenerate or retry it:
- Payment-state records (liabilities, attempts, files, status uploads, ledger events) have point-in-time recovery with an RPO of near zero, through a synchronous, durable transaction log. Other data may use a 24-hour RPO.
- After any restore, file generation stays blocked until reconciliation against the employer's status records and bank references passes.

**Backup and durability coverage per store (Proposed (not yet decided)).**

| Store | Protection | Retention and deletion |
|---|---|---|
| Operational DB and ledger | PITR with synchronous log for payment state; daily backups with separate keys | 35-day backups; restore replays the deletion log |
| Evidence object store | Versioned storage plus backups with separate keys | 35 days; lifecycle deletion per plan v3 §2b |
| Research store | Its own backups with separate keys, restorable only by the research role | 35 days; withdrawals and deletions replayed on restore |
| Audit store | Native write-once durability; no separate backup copy | At least 1 year |
| Tester bucket | No backup | Deleted within 30 days of the G-V report |
| Analytics and waiting list | Backups with separate keys | 35 days; deletions replayed on restore |

---

## 10. Non-functional requirements

Plan v3 does not set numeric targets for availability or latency. The figures below are **Proposed (not yet decided)** and sized for the pilot and for about 50 employers, the range the economic model looks at (plan v3 §2e shows durable break-even at 30 to 44 employers).

| Area | Proposed target | Reasoning |
|---|---|---|
| Availability | 99.5% monthly for app API and portal | Saving is monthly and payday-centred; brief outages are tolerable, but payday and file windows are not |
| Payday windows | No planned maintenance on any employer's payday or the two days before C_k | File approval and nudges are time-bound |
| App API latency | p95 under 500 ms for reads, under 1.5 s for uploads (excluding network) | Small payloads; statement upload is the heavy path |
| Award computation | A full cycle for one employer completes in minutes | At 250 enrolled per employer, this is a small batch |
| Scale | ~50 employers × up to ~250–400 enrolled ≈ 12,500–20,000 participants; about 50 cycle runs a month | Fits a single PostgreSQL primary with a replica; no sharding needed |
| Evidence volume | One statement per participant per cycle, plus baseline and T_3 full statement | Object store sized by count, not throughput |
| Data durability | Backups 35 days; tested restore | Plan v3 §2d, §4 |
| Recovery objectives | Payment state (liabilities, attempts, files, status uploads): RPO near zero via PITR and a synchronous transaction log. Other data: RPO 24 hours. RTO under 8 hours | File generation blocked after restore until reconciliation against employer status records and bank references passes |

The binding constraint at 50 employers is not compute. It is manual review minutes and employer admin (plan v3 §2e). The architecture keeps review fast (queue, dedupe, no-download viewer) and leaves room for PDF parsing and bank signature checks later (plan v3 §2b automation path).

---

## 11. Observability and alerting

Logs and metrics use pseudonymous IDs and never contain amounts (plan v3 §4). Crash reports are PII-scrubbed and kept 90 days; if the crash vendor is outside India, self-host instead (plan v3 §2d).

**Alerts required by plan v3 §4:**
- review-queue age (items approaching T_k + 10);
- reconciliation gaps (which also block the next file);
- payout failures (`failed_retry_due` counts);
- lines stuck in `alt_account_required`.

**Further alerts (Proposed):** file not approved within a set time before C_{k+1}; beneficiary deactivation overdue; audit chain hash mismatch; spikes in failed logins, recovery requests or account changes (account takeover signal); deletion jobs failing; backup or restore-test failure; a rejected duplicate file generation or replayed status file (logged, not an error, but counted); file generation blocked after restore; award-line error rate approaching 2% in a cycle, which is a pilot stopping rule (plan v3 §2f).

**Dashboards (Proposed):** cycle progress per employer, queue health, reconciliation status and holds by reason code, with no per-person amounts outside the access-logged ops console.

---

## 12. Technology choices

| Area | Choice | Status | Rationale |
|---|---|---|---|
| Mobile app | Cross-platform: React Native or Flutter | Open (plan v3 §4) | One codebase for Android and iOS; both can call native modules for the UPI hand-off. The team picks based on skills |
| UPI hand-off | Native module: Android intent to the UPI app; iOS shows details to copy | Decided (plan v3 §3) | iOS intent support differs; plan avoids depending on it **[assumption — verify]** |
| Backend language | Whichever the team knows best | Open (plan v3 §4) | Speed and safety over fashion |
| Database | Managed PostgreSQL | Decided (plan v3 §4) | Unique keys, transactions, mature tooling for an append-only ledger |
| Employer portal | Server-rendered | Decided (plan v3 §4) | Small surface, fewer client-side risks, easy MFA |
| Hosting | Managed containers in an Indian cloud region | Decided in shape; provider open | Data location; low ops overhead |
| KMS | Managed key service in the same region | Shape decided; provider open | Field keys, hash keys, signing keys |
| Job scheduler | In-process scheduler with a durable job table | Proposed (not yet decided) | Fits the monolith; jobs are low volume |
| Statement parsing, OCR, Account Aggregator | Not in MVP | Decided (plan v3 §3) | Manual review first; AA only through a regulated partner later |

---

## 13. Phase 4 architecture direction (Proposed)

Finance 101's long-term vision is an all-in-one personal-finance app. Savings is the wedge: Phases 0–3 are unchanged, and the platform is **Phase 4**, built only after Phase 3 says Go (plan v3 all-in-one vision amendment). Phase 4 has no fixed scope or budget. Everything in this section is **Proposed (not yet decided)**. The full product picture is in [09-vision-and-platform.md](09-vision-and-platform.md).

**Data source.** Account Aggregator (AA) data through a regulated partner acting as, or for, a financial-information user (FIU), with the user's consent. Only regulated FIUs can receive AA data **[assumption — verify]**. No SMS reading and no screen scraping. A licence of our own is a later option, not decided.

**New modules (inside the same modular monolith unless load says otherwise):**
- **Aggregation:** manages AA consents, fetches, linked accounts and balances; stores consent artefacts and fetch logs.
- **Expenses:** categorises transactions with deterministic rules; no free-form AI and no transaction data sent to any model.
- **Investments view:** a read-only display of the user's own holdings with factual labels; never names, ranks or recommends a holding, fund or platform (§2c "Investment display" row).
- **Wellness score:** a transparent 0–100 score from a published formula (months of emergency cover, savings rate, debt-to-income, goal progress, protection basics); generic ways to raise it; never presented as a credit score; no product recommendations (§2c "Wellness score" row).
- **Goals (extended):** on-track plans across all linked accounts.

**Data stores.** A separate encrypted aggregated-data store in India for linked accounts, balances, transactions and holdings, with its own keys; a consent store for AA consent records; and a derived-metrics store for categories and score inputs. None of these is visible to any employer role, to analytics or to any model.

```mermaid
flowchart LR
    USER["User consent in app"]
    PARTNER["Regulated AA partner (FIU)"]
    FIP["Banks and other financial information providers"]
    subgraph P4["Finance 101 Phase 4 modules, India region"]
        AGG["Aggregation"]
        EXP["Expenses (rules-based categories)"]
        INV["Investments view (read-only)"]
        WEL["Wellness score (published formula)"]
        GOLX["Goals on-track across accounts"]
    end
    subgraph STORES["Phase 4 data stores, India region"]
        AGGDB[("Aggregated data store, own keys")]
        CONS[("AA consent records")]
        MET[("Derived metrics")]
    end
    WALL["Employer roles, analytics and models: no access"]

    USER -->|"consent"| PARTNER
    FIP -->|"financial information"| PARTNER
    PARTNER -->|"consented data"| AGG
    AGG --> AGGDB
    AGG --> CONS
    AGGDB --> EXP
    AGGDB --> INV
    EXP --> MET
    MET --> WEL
    MET --> GOLX
    AGGDB -.->|"blocked"| WALL
```

**AA for pilot verification (decided 2026-12-21).** Verified AA balances replace statement uploads for consenting pilot users. It goes live only if a regulated AA partner is contracted by G-V, counsel and the statistician agree, and AA passes the G-V evidence test. Otherwise the pilot runs on statement uploads as planned. The evidence module therefore accepts an AA balance as an evidence source alongside statements.

**Phase 4 gates** (plan v3): an AA partner contract and regulatory opinion; a DPIA for aggregated data; a security uplift (re-run VAPT, review encryption scope); consumer-tier pricing; G-L1 sign-off on the investment display and wellness score. Security and privacy detail is in [05-security-privacy.md](05-security-privacy.md) §12a.

---

## 14. Architecture decision records

Short ADRs. "Status: Accepted" means plan v3 decides it; "Proposed" means this document suggests it.

| ADR | Decision | Status | Context and consequence |
|---|---|---|---|
| ADR-01 | We never hold or route user or employer money, but we do issue payment instructions | Accepted (plan v3 §2a, §2e); controls Proposed | No wallet, no pooled account; payouts run through the employer's bank under P-Bank. The match file is a payment instruction: a duplicate or wrong file can cause a wrong transfer. That risk is controlled by immutable liabilities, separate payout attempts, idempotency keys, one active file version per employer and run, reconciliation that blocks the next file, near-zero RPO for payment state and post-restore reconciliation |
| ADR-02 | Modular monolith backend | Accepted (plan v3 §4) | One deploy, internal module boundaries; can split later if needed |
| ADR-03 | P-Bank is the only route built for the efficacy pilot | Accepted (plan v3 §2a, §3, §6) | P-Slip states and P-Provider webhooks are designed for in the schema but not built |
| ADR-04 | Immutable AwardLiability plus PayoutAttempt and PayrollFileLine; state is a derived projection over append-only signed events; corrections by negative event plus superseding liability | Accepted rule (plan v3 §2a); model Proposed | No updates or deletes; only the two bank-driven exits from `credited` exist; per-file invariant by attempt, per-participant by liability |
| ADR-05 | High-water-mark reward basis computed server-side | Accepted (plan v3 §2b) | The app never computes awards; it only displays them |
| ADR-06 | All stores in an Indian region | Accepted (plan v3 §2d, §4) | Push services are the known exception and carry no amounts or names **[assumption — verify]** |
| ADR-07 | Fixed employer report schema with minimum cell 25, complementary suppression and differencing protection, enforced in code | Cell 25 accepted (plan v3 §2d, §2f); remaining controls a G-L3 requirement | No Programme owner query can return an individual; derivability tests in CI |
| ADR-08 | Scripted coach, no free-form AI in the MVP | Accepted (plan v3 §2c, §3) | Locked copy library reviewed by counsel |
| ADR-09 | Manual evidence review with no-download viewer | Accepted (plan v3 §2b, §3) | Reviewer enters extracted values; parsing later |
| ADR-10 | Concealed allocation revealed after baseline acceptance | Accepted (plan v3 §2f) | Randomisation module holds blocks; every reveal logged |
| ADR-11 | Research data in a separate schema with a steward-held linking key and a controlled analysis workspace | Accepted in principle (plan v3 §2d, §4); workspace and physical separation Proposed | Product team cannot relink research rows; only reviewed aggregate outputs leave |
| ADR-12 | Server-rendered employer portal and ops console | Accepted for portal (plan v3 §4); Proposed for console | Same web tier, separate roles and MFA |
| ADR-13 | In-process job scheduler with durable job table | Proposed | Avoids a separate queue service at pilot scale |
| ADR-14 | Monthly files carry beneficiary references, never account numbers | Accepted (plan v3 §2d) | Account details leave us once, at beneficiary set-up, inside a step-up authenticated session |
| ADR-15 | The employer pay calendar alone defines P_k, T_k, files and research windows | Accepted (plan v3 §3 item 2, as amended) | The user sets only a reminder preference |
| ADR-16 | Eligibility by signed per-person token or minimal employer file; legal name from that record | Proposed; G-L3 and contract decide | No full staff list; a self-entered name never passes the name match |
| ADR-17 | Goals are user-declared labels over one nominated account; the award engine reads account-level AB and H only, with H reset each programme year | Accepted rule (plan v3 multi-goal amendment, §2b); model Proposed | One statement a month still covers everything; allocation can't be gamed for money because it never affects awards |
| ADR-18 | Growth calculators run on the device only, and growth features contain no external links | Accepted rule (plan v3 growing-money amendment, §2c); implementation Proposed | Calculator inputs and rates never reach us, so there is nothing to leak or analyse. No links, referrals or platform names anywhere, which keeps the hand-off conflict-free under the covenant and inside the §2c "Growing money" row |
| ADR-19 | MVP modules must not block Phase 4 aggregation | Proposed | The account model keeps a nominated account as one role of a general linked-account record, so a participant can later hold several linked accounts without a schema rewrite; evidence keeps a pluggable source type (statement now, AA balance later); goals reference accounts by ID rather than assuming one; the award engine keeps reading only the nominated account's AB and H, so aggregated accounts can never change awards |

---

## 15. Open decisions

- **Account-change payout policy** (05 §7.1): Proposed, pending G-L2 and G-L3.
- **Eligibility mechanism, legal-name source and beneficiary disclosure** (§4.1, §4.2): Proposed; G-L3 and the contract decide.
- **Participation payment for arm A only or all arms:** default arm A pending G-S and final registration; the design supports both.
- **Research withdrawal rule** (§4.1): Proposed default; ethics committee and G-L3 decide. Uncertain.
- **Data steward:** to be named at G-S.
- **Employer report controls** (§4.7): final controls are a G-L3 requirement.
- **Research store physical separation:** G-L3.
- **Whether HR may ever see an enrolment list:** not allowed in this design; any such need is an open decision for G-L3 and the contract.
- **Quiet-hour times, NFR targets, job scheduler choice, cloud provider:** not decided.
- **Goals (Proposed):** the Goal and GoalAllocation fields, whether allocations may exceed the balance (shown as over-allocated) or are capped at it, whether an Emergency jar can be deleted or only archived, and the limit on the number of goals.
- **Growth (Proposed):** the unlock rule (AB at the last accepted cutoff covering 1 month of the Emergency jar's essential costs; the product founder and G-L1 decide), whether the unlock can be lost if a later accepted AB drops below that, and when after T_3 the hold-back clears (the next day or after the data lock). G-L1 must confirm the growth content stays outside SEBI's investment-adviser and research-analyst rules **[assumption — verify]**; the statistician confirms the hold-back at G-S.
- **Goal on-track window (Proposed):** what "recent saving" means for the on-track view and what it shows with too little history.
- **Phase 4 (Proposed, no fixed scope or budget):** AA partner and FIU route **[assumption — verify]**; whether aggregated data lives in a separate database; categorisation rules; G-L1 sign-off on the wellness-score formula (decided 2026-12-22); the AA partner for pilot verification, which is needed by G-V rather than Phase 4. See [09-vision-and-platform.md](09-vision-and-platform.md).
- **Programme-year boundary:** how "the last accepted cutoff of the previous year" is determined when a renewal is late or the payroll calendar changes, and what happens if the participant had no accepted cutoff late in that year.
- **Expected net figure:** how payroll supplies an authoritative calculation (plan v3 §2a) is not defined.
