# 05. Security and privacy

Purpose: set out how Finance 101 (working name), a goal-based savings builder that also teaches users to grow their money, protects participants, their money routes and their data, and how each control maps to the legal questions that the opinion gates must settle.

Source: plan v3 multi-goal and growing-money amendments (2026-12-21), §2c "Growing money" row, §2d (pre-build procurement pack: tester protocol, data-flow map, threat model, recovery, incident plan, audit log, backup erasure, payroll files), §4 (security baseline, monitoring), §2c (opinion gates G-L1, G-L2, G-L3; SEBI coaching matrix; role hypothesis), §2b (controls), §2f (stopping rules, ethics), §3 (MVP spec); exploration summary §6 and §8.

Related documents: [01-product-overview.md](01-product-overview.md), [02-features.md](02-features.md), [03-user-journeys.md](03-user-journeys.md), [04-architecture.md](04-architecture.md), [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md), [07-pilot-and-analytics.md](07-pilot-and-analytics.md), [08-delivery-roadmap.md](08-delivery-roadmap.md), [09-vision-and-platform.md](09-vision-and-platform.md).

**Status of this document.** Plan v3 §2d is "draft v0.2" of the procurement pack. Several items, including the MSA, DPA, sub-processor list and policies, are not yet drafted (plan v3 §2d). Every legal statement below carries the **[assumption — verify]** tag from plan v3 and names the gate that owns it. No opinion has been received yet. Where this document goes beyond the plan (for example a role-permission matrix), it is marked **Proposed (not yet decided)**.

---

## 1. Security baseline

From plan v3 §4:

- **OWASP ASVS level 2** for the API, and **OWASP MASVS** for the mobile app.
- **Field encryption** with keys in a KMS.
- **MFA and least-privilege access** for staff and for employer portal users.
- **Device binding** for the app.
- **No ad SDKs.**
- **Dependency scanning and static analysis** in CI.
- **Rate limits** and **tested restores**.

From plan v3 §1, the release discipline is part of the baseline:

- code freeze, then **final VAPT** by an independent firm on the frozen release candidate;
- **remediation and retest**, with no new features during remediation;
- a **second retest** if a fix redesigns authentication, recovery or the ledger;
- **no participant is enrolled** until the final VAPT has no open high or critical finding and ethics approval is granted (the pre-enrolment gate).

Supporting controls (Proposed, to meet ASVS L2): TLS everywhere; certificate pinning in the app; secrets only in the KMS or a secret store; separate keys for the audit store and backups (plan v3 §2d); ledger signing keys in the KMS.

---

## 2. Authentication, authorisation and roles

### 2.1 Authentication

| Who | How | Plan basis |
|---|---|---|
| Employee | Phone number and a one-time login code by SMS (auto-filled), then device binding. Anti-phishing copy, used everywhere: "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." | §3, §2d |
| Employee on a new device, same number | Login code, then 72 hours read-only and 7 days with no account or VPA change; old device and registered email are notified | §2d recovery |
| Employee with a new number | Request from the old device, or a web form verified by a code to the registered email plus a fresh statement showing the holder name; old number notified | §2d recovery |
| Programme owner, Payroll approver | Employer portal with MFA. Revealing beneficiary account details needs step-up authentication (Proposed (not yet decided); G-L3 and the contract decide) | §3 |
| Invitee (eligibility) | A per-person signed eligibility token (single-use invite code) issued by the employer from its HR system, or a match against a minimal employer file (employee ID, work-email hash, legal name, tenure-eligible flag). Each record has provenance, an expiry, a leaver update and a retention rule; no full staff list ever reaches us (Proposed (not yet decided); G-L3 and the contract decide) | §2f eligibility |
| Ops reviewer, Support | Ops console with MFA and least privilege; all access logged | §3, §4 |

### 2.2 Device binding

On first login the app generates a key pair held in the platform's secure hardware where available, and registers the public key with the backend (Proposed). Requests that change money-relevant data are signed by the device key. Money-relevant data includes the nominated account, the VPA, consents and deletion. A new device starts the recovery limits above. Device binding is the main control against the SIM-swap account takeover in the threat model (§6).

### 2.3 Roles and permissions

Plan v3 names the portal's two roles and the console's functions. The matrix below is **Proposed (not yet decided)** and turns them into least-privilege permissions.

| Capability | Employee | Programme owner (HR) | Payroll approver | Ops reviewer | Support |
|---|---|---|---|---|---|
| Own profile, goal jars and allocations, progress, awards | Yes | — | — | — | — |
| Fixed suppressed report (counts only, min cell 25, §11.1) | — | Yes | Yes | — | — |
| Programme-level award total (rupees) | — | — | Yes | — | — |
| Who enrolled (any individual) | — | Never | Only as file lines: name, employee ID, award type, gross amount, beneficiary reference | — | — |
| Account number and IFSC | Own only | Never | Once per participant at beneficiary set-up, step-up, no-store, audit-logged | — | — |
| Employer's monthly access report | — | Yes | Yes | — | — |
| Beneficiary set-up and deactivation tasks | — | — | Yes | — | — |
| Generate, download, approve match file; upload status | — | — | Yes | — | — |
| See individual balances, transactions, withdrawals, statements, debts, or app usage or engagement | Own only | Never | Never | Via evidence review only | Never |
| See award-derived data (award type, amounts) for individuals | Own only | Never | File lines only | Ledger role only; never on reviewer dashboards | Never |
| Review evidence (no-download viewer, arm hidden) | — | — | — | Yes | — |
| Hold and release award liabilities with reason code; flag possible takeover | — | — | — | Yes | — |
| Post ledger corrections | — | — | — | Yes, second person approves (Proposed) | — |
| Support lookup (status, not evidence images) | — | — | — | Yes | Yes |
| Recovery checklist steps | — | — | — | Yes | Yes (trained staff) |
| See unrevealed allocations | — | — | — | Never | Never |

**The employer access statement** (used in every doc):
- **Programme owner (HR) and managers:** suppressed aggregate reports only. They never see who enrolled.
- **Payroll approver (authorised payroll roles only):** each participant's name, employee ID, award type, gross amount and beneficiary reference in files. They also get one-time account number and IFSC at beneficiary set-up.
- **No employer role, ever:** balances, transactions, withdrawals, statements, debts, or individual app usage or engagement.

The disclosure to payroll happens only with the participant's recorded sponsorship-sharing consent. If HR ever needs an enrolment list, that is an open decision for G-L3 and the contract; this design doesn't provide one. Access by employer staff outside authorised payroll roles to individual data is a pilot stopping rule (plan v3 §2f).

---

## 3. Data classification

**Proposed (not yet decided)** classification, used to pick controls.

| Class | Examples | Controls |
|---|---|---|
| C1 Financial identifiers | Account number, IFSC, VPA | Field encryption; keyed hash for uniqueness; leaves us once at beneficiary set-up; never in logs, files or notifications |
| C2 Financial evidence | Statements (with third-party counterparties), extracted balances, employer credits | Object store with per-object encryption; no-download viewer, watermarks, counterparty masking; retention per plan v3 §2b |
| C3 Money records | Award liabilities, payout attempts, ledger events, payroll files, status uploads | Append-only signed events; idempotency keys; near-zero RPO; file controls; access-logged |
| C4 Identity and contact | Name, phone, work email, employee ID, device keys | Field encryption where feasible; minimum use in vendors |
| C4a Goal data (Proposed) | Goal names (free text written by the user), targets, dates, declared allocations, reached and archived status | Personal data: goal names can reveal health, family, religion or debt. Field-encrypted names; kept out of analytics (events carry goal type only); never sent to the employer, any vendor notification or any model; never on the lock screen; deleted with the account; never read by the award engine or the ready-to-grow unlock |
| C4b Growth calculator inputs (Proposed) | Sums, rates, horizons and goal dates typed into the three growth calculators, and their results | Stay on the device and are never sent to us; there is no calculator endpoint. Analytics records only `calculator_used` with the calculator type, with no amounts or rates. Growth events (`growth_lesson_completed`, `ready_to_grow_unlocked`, `ready_to_grow_viewed`) carry no amounts. External holdings are never tracked |
| C5 Research and pseudonymous | Research data, audit logs, backups, pseudonymous metrics | Treated as personal data (plan v3 §2d); key separation; no row-level download |
| C6 Aggregates | Reports with cells of 25 or more | Suppression in code |
| C7 Public content | Lessons, scripted flows | Counsel review; locked copy library |

**Pseudonymous IDs are personal data.** Audit logs, research data and backups are treated as personal data unless G-L3 concludes that what remains cannot reasonably be linked to a person. Employer IDs, timestamps and payroll records could make relinking possible. v2's claim that deleting the lookup leaves logs "unlinked" is withdrawn (plan v3 §2d). **[assumption — verify]** (G-L3)

---

## 4. Data-flow map and retention schedule

Reproduced from plan v3 §2d. Each vendor's processing location must be confirmed from its DPA during Phase 0. Where the table says "India", that is a requirement, not a finding.

| Flow | Data | Destination and location | Protection | Retention |
|---|---|---|---|---|
| App to API | Account data | Our backend, India | TLS, device binding, field encryption | Life of the account; erased within 30 days of deletion |
| Goals (Proposed) | Goal names (free text), type (emergency or custom), targets, optional dates, user-declared allocations, status | Our backend, India, only. Never to analytics (type only), the employer (at most suppressed counts of goals reached), push, email, SMS, support exports or any model | Field-encrypted names; generic notifications; no free text to any model | Life of the account; erased with the account within 30 days of deletion |
| Login codes | Phone number and code | SMS gateway, India (DLT registration **[assumption — verify]**) | Code only | Vendor minimum |
| Push | Device token and generic text, with no amounts or names | Google and Apple push services, outside India **[assumption — verify]** | Pseudonymous tokens | Set by the vendor |
| Email | Address and text without amounts | Email vendor, India preferred | DPA | Vendor minimum |
| Crash reports | Device details, scrubbed traces | Vendor, or self-hosted if the vendor is outside India | PII scrubbing | 90 days |
| Support | In-app ticket text | Helpdesk, India preferred | No evidence images | 1 year after closure |
| Name match | Account holder name on the bank-generated statement compared with the legal name from the employer's eligibility record, after normalisation (case, initials, spacing, salutations); a mismatch goes to manual review with a documented reason; a self-entered name is never enough (Proposed (not yet decided), G-L3) | In-house comparison on the statement name. If a penny-drop or verification vendor is used, it gets account number, IFSC and name, under a DPA | Minimum fields; no vendor until G-L3 approves it **[assumption — verify]** | Result only; the vendor deletes the rest per its DPA |
| Evidence | Statements, which include counterparties (third-party data) | Our object store, India | Per-object encryption; no-download viewer; watermarks; counterparty masking where possible; counterparties never extracted | §2b window (until 90 days after the cycle's payment or the research data lock, whichever is later) |
| Tester data | G-V statements and harness logs | Separate bucket, India | Tester protocol | 30 days after the G-V report |
| P-Bank beneficiary set-up | Name, account number, IFSC, employee ID | Employer finance and its bank portal, once per participant | Shown once inside an MFA payroll session with step-up authentication; expires after 48 hours; never in URL parameters; no-store; every view audit-logged; never email (Proposed (not yet decided), G-L3 and contract). Employer adds the beneficiary and confirms | Employer deactivates the beneficiary within 30 days of programme exit or an account change, and confirms. Bank-side records are kept as banking law requires, which is outside our control **[assumption — verify]** |
| Account change | New account details; deactivation of the old | Same as set-up | 7-day hold; old-device and email notice | As above |
| Payroll file | Employee ID, name, cycle, award type, gross amount, beneficiary reference | Employer payroll | File controls (§4.1) | Employer deletes it, per the DPA |
| Recovery form | Fresh statement showing the holder name | Our object store, India | Same as evidence | Deleted 30 days after recovery closes |
| Transaction-reference hashes | Keyed hashes for dedupe | Ledger, India | Key held in KMS | With the ledger |
| Reports | Fixed schema: counts only, minimum cell 25, complementary suppression, differencing protection (§11.1); programme-level award total to Payroll approver only | Programme owner; Payroll approver | Enforced in code; derivability tests in CI | Per contract |
| Research data | Pseudonymised data; the linking key is held by a data steward (Proposed: an independent named person at the reviewing institution, or the statistician, named at G-S) | Separate store and controlled research workspace, India | Approved analysis code runs on row-level pseudonymous data; only reviewed aggregate outputs leave; never a row-level download | The approved period; on research withdrawal, see §11.2 |
| Eligibility records | Employee ID, work-email hash, legal name, tenure-eligible flag, provenance, expiry (Proposed) | Our backend, India | Field encryption; signed tokens; no full staff list | Until expiry or use, then per the agreed retention rule; leaver updates by employee ID |
| Product analytics (Proposed) | First-party events: pseudonymous IDs; no amounts, names or arm; eligibility events carry only eligible or ineligible; award-derived events stay in the ledger and research store | Our backend, India; no third-party analytics vendor in the MVP | Product roles only; award-derived data visible only to ledger and research roles | 13 months; deleted with the account |
| Consumer waiting list (Proposed) | Email or phone, consent timestamp | Our backend, India | Minimal fields | Deleted on request or 24 months after the last contact |
| Audit logs | Pseudonymous IDs, employer ID, timestamps | Write-once storage, India | Separate keys | At least 1 year |
| Backups | Operational DB, evidence, research, analytics and waiting list; the audit store relies on native write-once durability; the tester bucket is not backed up | India | Separate keys; payment state also has point-in-time recovery with near-zero RPO | 35 days; restore replays the deletion log, and file generation stays blocked until reconciliation passes |

SMS, push and email vendors learn that a person uses the app, and when. To limit this, SMS is used only for login codes and reminder text stays generic (plan v3 §2d).

### 4.1 Payroll file controls

From plan v3 §2d:
- The portal generates a file on demand. The link lasts 48 hours, works once per approver and is watermarked. Files are never sent by email.
- Under P-Bank, account details go to the employer once, at beneficiary set-up. Monthly files carry beneficiary references, not account numbers.
- We parse uploaded status files and then delete them. Each status file's hash is kept, so replaying a file is a no-op; file generation is idempotent on employer + run + version, with only one active immutable file version per employer and run (Proposed; see [04-architecture.md](04-architecture.md)).
- The employer deletes downloaded files when the run closes, except records the law requires. The approver confirms this when approving the next file.

### 4.2 Data-flow diagram with trust boundaries

```mermaid
flowchart LR
    subgraph DEVICE["Trust boundary: employee device"]
        APP["Finance 101 app"]
        UPIAPP["UPI app"]
    end

    subgraph OURS["Trust boundary: Finance 101, India region"]
        API["Backend API"]
        OBJ[("Evidence and recovery object store")]
        PG[("Operational DB and ledger")]
        RES[("Research store, pseudonymised")]
        WS["Controlled research workspace"]
        ANL[("First-party analytics and waiting list")]
        AUD[("Write-once audit store")]
        BAK[("Backups, 35 days")]
        CONSOLE["Ops console, no-download viewer"]
    end

    subgraph TESTER["Trust boundary: tester panel, Phase 0 only"]
        TBKT[("Separate tester bucket")]
    end

    subgraph EMPLOYER["Trust boundary: employer"]
        HRS["Employer HR system"]
        PORTAL["Employer portal sessions"]
        PAYR["Payroll"]
        EBANK["Employer bank portal"]
    end

    subgraph VENDORS["Trust boundary: vendors"]
        SMS["SMS gateway, India"]
        PUSH["Push services, outside India"]
        MAIL["Email vendor"]
        DESK["Helpdesk"]
        CRASH["Crash reporting"]
    end

    subgraph STEWARD["Trust boundary: data steward"]
        KEY["Research linking key"]
    end

    BANKS["Employee banks"]
    STAT["Statistician"]

    APP -->|"account and goal data over TLS, device-signed"| API
    APP -->|"statements, metadata stripped"| OBJ
    APP -->|"scrubbed crash traces"| CRASH
    APP -->|"hand-off, no PIN seen by us"| UPIAPP
    UPIAPP --> BANKS
    API --> PG
    API --> AUD
    PG --> BAK
    OBJ --> BAK
    CONSOLE -->|"view only, access-logged"| OBJ
    PG -->|"pseudonymised outcomes"| RES
    KEY -.->|"held apart"| RES
    RES --> WS
    WS -->|"reviewed aggregate outputs only"| STAT
    APP -->|"pseudonymous events, no amounts or arm"| ANL
    HRS -->|"signed eligibility token or minimal file"| API
    API -->|"login code only"| SMS
    API -->|"generic text, no amounts or names"| PUSH
    API -->|"text without amounts"| MAIL
    API -->|"ticket text, no images"| DESK
    API -->|"fixed suppressed counts, min cell 25"| PORTAL
    API -->|"step-up session, shown once: name, account, IFSC, employee ID"| PORTAL
    API -->|"monthly file: beneficiary ref, gross amount"| PORTAL
    PORTAL --> PAYR
    PAYR --> EBANK
    EBANK -->|"credit with programme narration"| BANKS
    PORTAL -->|"status file, hash kept, file deleted after parsing"| API
```

The two flows that cross the employer boundary to payroll carry the most risk: the one-time beneficiary disclosure (full account details, once) and the monthly file (references and gross amounts). Everything that reaches the Programme owner is the fixed suppressed report. The eligibility flow crosses the other way and carries only the minimum the employer must supply.

---

## 5. Interim tester-panel protocol

Needed before any real statement is collected, and approved by privacy counsel by W4 (plan v3 §2d, §1 gate G-L3). It governs the throwaway UPI harness (step 0.4) and the G-V adversarial evidence test (step 0.5).

- **Who:** adult volunteers, not employees of any prospect. Each signs a written consent naming the purpose (the G-V test and the UPI harness only).
- **Notice:** what is collected, who sees it, how long it is kept, and how to withdraw.
- **Redaction:** testers may redact counterparty names before upload. Our viewer masks counterparties where the format allows.
- **Handling:** a separate storage bucket in India, a no-download viewer, two named reviewers, and access logs.
- **Retention:** raw statements are deleted within 30 days of the G-V report. Only the aggregate results and the forgery corpus are kept, with genuine statements excluded from the corpus.
- **Withdrawal:** deletion within 7 days of a request.

Our likely role for the tester panel is fiduciary, under the tester protocol (plan v3 §2c role hypothesis) **[assumption — verify]** (G-L3).

---

## 6. Threat model

From plan v3 §2d, with the module that carries each control (see [04-architecture.md](04-architecture.md)).

| Threat | Scenario | Controls | Test | Module |
|---|---|---|---|---|
| Account takeover | SIM swap, then changing the nominated account to divert P-Bank payouts | Device binding. An account change needs name-matched re-verification, a 7-day hold, and notice to the old device and email | Recovery drill; VAPT | Identity; Nomination |
| Forged or replayed evidence | Edited or shared statements | §2b controls (global dedupe, second reviewer on flags, seeded items, T_3 full statement cross-check); monthly cap | G-V; seeded items | Evidence |
| Recycled savings | Withdraw and redeposit to earn again | High-water rule | G-V scripted cases | Ledger |
| Wrong VPA | Payments to a VPA that doesn't reach the nominated account | Binding test (§2b) | G-V | Nomination |
| Shared accounts | Two participants nominate one account | One participant per account hash | G-V | Nomination |
| Insider misuse | A reviewer copies statements | Two named reviewers; no-download viewer; access logs reviewed weekly | Log audit | Evidence; Audit |
| Employer over-reach | A manager asks for individual data | Contract; portal roles; suppression in code; access report to the employer | Tabletop | Reporting; Identity |
| Beneficiary-record leak | Account details persist in a treasury portal | Deactivation duty and confirmation; DPA audit right | Contract audit | Nomination |
| Payroll file leak | A CSV left on a shared drive | File controls (§4.1) | Contract audit right | Payroll files |
| Duplicate or wrong payment instruction (Proposed controls) | A file regenerated or a status file replayed, or a restore loses payment state, so a liability is paid twice | Immutable liabilities; separate payout attempts; idempotency keys (employer + run + version, liability + attempt, status-file hash, bank reference); one active file version per employer and run; near-zero RPO for payment state; post-restore reconciliation | Replay and restore tests in CI and staging | Ledger; Payroll files |
| Beneficiary disclosure leak (Proposed controls) | Account details exposed through a forwarded link or browser cache | Shown only in an MFA session with step-up; once; 48-hour expiry; nothing in the URL; no-store; every view audit-logged | VAPT | Nomination |
| Ineligible or impersonated enrolment (Proposed controls) | Someone enrols with another person's invite or a self-entered name | Signed single-use eligibility token or minimal employer file; legal name from the employer record; statement name match | VAPT; acceptance tests | Identity |
| Goal-name exposure (Proposed controls) | A sensitive goal name (a medical cost, a wedding, a debt) leaks through a lock-screen notification, analytics, an employer report, a support screen or a model | Field-encrypted names; notifications never carry goal names or amounts; analytics carry type only; employer sees at most suppressed counts of goals reached; no free text to any model; support lookup shows no goal names (Proposed) | Copy review; derivability tests; VAPT | Goals; Notifications; Reporting |
| Growth content read as advice, or a "Finance 101 recommended" scam (Proposed controls) | A user treats a lesson or calculator illustration as a recommendation and moves their buffer into a risky product; or a scammer poses as us, or as a platform "recommended by Finance 101", to sell investments | §2c "Growing money" row; factual, dated, counsel-reviewed lessons naming no product, fund, bank or platform; user-entered rates, example rates labelled as illustrations; ready-to-grow unlocks only when the verified AB covers a 1-month buffer; no links, referrals or commissions. Copy: "We never recommend any platform, fund or adviser. Check the platform is SEBI-registered. Past returns don't guarantee future returns." | Counsel copy review; G-L1; red-item sweep (remove within 24 hours, plan v3 risk 15) | Growth; Notifications |
| Allocation gaming (Proposed controls) | A user shifts declared allocations between goals, or marks goals reached, hoping to earn more | Allocation is never read by the award engine; the match uses account-level AB above H only; marking a goal reached never claws back or adds a match | Unit tests on the high-water engine | Goals; Ledger |
| Support impersonation | A scammer poses as us | Support only in the app; we never call. Copy: "Finance 101 asks for its own login code only inside the app. Our support never asks for it, and we never ask for a bank or UPI OTP, PIN or password." | Copy review | Notifications |
| Vendor incident | Push service, helpdesk or verification vendor breached | Minimal content; DPAs | Vendor review | All |
| Re-identification | Research data or logs linked back to people | Key separation; no free text; fixed report schema with complementary suppression and differencing protection; controlled research workspace; treated as personal data | Ethics review; derivability tests | Reporting; Research store |

**Residual risks worth naming.** Under P-Bank, employer credits reveal a participant's arm, so blinding is partial and payroll can work out a participant's arm from the award lines; the research consent says so (plan v3 §2b, §2f). Bank-side beneficiary records persist outside our control **[assumption — verify]**. Push vendors outside India learn that a device has the app **[assumption — verify]**.

---

## 7. Recovery design

From plan v3 §2d:

- **Lost device, same number:** the user logs in on the new device with a login code. The app is read-only for 72 hours, and the account and VPA can't change for 7 days. The old device and the registered email are told.
- **New number:** the user requests the change from the old device if they still have it. Otherwise they use a web form, verified by a code to the registered email and a fresh statement showing the holder name. The old number is told.
- **Payouts keep going to the account already verified.** This rule applies to device or number recovery only, not to account changes (§7.1).
- **Trained ops staff** handle recovery from a scripted checklist, never by phone, and every step is logged.

The recovery form's statement is stored like evidence and deleted 30 days after recovery closes (plan v3 §2d).

### 7.1 Account change: hold and payout policy

Changing the nominated account or the VPA restarts verification and starts a 7-day hold (plan v3 §2b). The employer gets a deactivation task for the old beneficiary and a set-up task for the new one. The new account must pass the same name match against the employer-supplied legal name (§4). The account-change reward rule (frozen old AB, transfers in from the old account counted as credits) is in [06-money-flow-and-ledger.md](06-money-flow-and-ledger.md).

**State-by-state payout policy. Proposed (not yet decided), pending G-L2 and G-L3.**

| Where the award stands | What happens |
|---|---|
| Not yet in a file (`computed`, `held`, `awarded`) | Held until the new account is verified, then paid to the new account |
| `in_file` or `approved`, not yet initiated | Payroll is asked to pull them. Pulled lines are superseded and re-issued to the new account. If payroll can't pull them, they are paid to the old verified account, unless the change is flagged as possible takeover (raised through recovery, or reported by the user), in which case payroll must pull them |
| `transfer_initiated` or `pending` | Complete to the old account; they can't be recalled |
| Returned transfers | Go to `failed_retry_due` and are retried to the new account once it is verified |

```mermaid
sequenceDiagram
    autonumber
    participant U as Employee app
    participant ID as Identity module
    participant NOM as Nomination module
    participant LED as Ledger
    participant OLD as Old device and email
    participant OPR as Ops reviewer
    participant PAY as Payroll approver
    participant AUD as Audit store

    U->>ID: Request account change, device-signed
    ID->>ID: Check device binding and read-only window
    alt Device in 72-hour read-only window or 7-day lock
        ID-->>U: Refuse, explain when change is allowed
    else Allowed
        ID->>NOM: Start change
        NOM->>OLD: Notice of account change
        NOM->>LED: Hold liabilities not yet in a file, account-change reason
        NOM->>PAY: Ask to pull lines in_file or approved but not initiated
        alt Payroll pulls them
            PAY->>LED: Pulled, lines superseded for re-issue to new account
        else Payroll cannot pull and no takeover flag
            PAY->>LED: Pay to old verified account
        else Takeover flagged
            NOM->>PAY: Pull is mandatory
            PAY->>LED: Pulled, lines superseded
        end
        Note over LED: transfer_initiated and pending complete to the old account
        NOM->>AUD: Account change requested event
        U->>NOM: Upload statement for new account
        NOM->>OPR: Name match against legal name, binding review
        OPR->>NOM: Verified
        Note over NOM: 7-day hold runs, start point to be decided
        NOM->>PAY: Task to deactivate old beneficiary and set up new one
        PAY->>NOM: Confirm deactivation and set-up
        NOM->>AUD: Beneficiary confirmations
        alt Hold ends with no dispute from old device or email
            NOM->>LED: Release held and re-issued liabilities to new account
            LED->>LED: Returned transfers retried to new account
            LED->>AUD: State change events
        else User reports it was not them
            NOM->>NOM: Cancel change, keep old verified account, set takeover flag
            NOM->>OPR: Open recovery checklist
            NOM->>AUD: Change cancelled event
        end
    end
```

The exact point at which the 7-day hold starts (request or verification) is **Proposed (not yet decided)**. Plan v3 says that the change "restarts verification and starts a 7-day hold" without fixing that point.

---

## 8. Audit-log specification

From plan v3 §2d.

**Logged events:**
- staff and employer logins, and role changes;
- evidence viewed, accepted or rejected;
- award computations and state changes;
- file generation, download, approval and upload;
- report views and exports;
- consent changes, and account or VPA changes;
- deletion requests and completions;
- rule-version changes and allocation reveals.

**Fields:** event ID, UTC time, the actor's pseudonymous ID and role, action, object type and pseudonymous ID, employer ID, result, request ID, and the hash of the previous event.

**Rules:**
- No direct identifiers in the log. Erasure deletes the link in the main database. The remaining entries are still treated as personal data and kept only for the stated period.
- Write-once storage in India, kept for at least 1 year. The CERT-In minimum is 180 days **[assumption — verify]** (G-L3).
- Each employer gets a monthly report of its own access.
- Insider-misuse control: reviewer access logs are reviewed weekly (plan v3 §2d threat model).

**Proposed (not yet decided):** a daily job verifies the hash chain and alerts on any break; audit keys are separate from operational keys.

---

## 9. Incident plan

From plan v3 §2d.

- **Severity levels:**
  - **Sev 1:** exposure of financial data or wrong payouts.
  - **Sev 2:** a breach of the privacy wall or a vendor incident.
  - **Sev 3:** availability.
- **Roles:** the technical founder leads the incident; the commercial founder runs communications. The grievance officer, counsel on call and the employer contacts named in each DPA are also involved.
- **Response:** triage within 1 hour, then contain and assess. **Every incident, whatever its severity, gets a reportability assessment after containment** against the legal criteria (CERT-In, the Data Protection Board, affected users) and the DPA criteria. The notification paths come from that assessment, not from the severity level.
- **Notifications:**
  - CERT-In within its window for reportable incidents, believed to be 6 hours **[assumption — verify]** (G-L3);
  - the Data Protection Board and affected users as the DPDP Rules require **[assumption — verify]** (G-L3);
  - employers as each DPA requires.
- **A Sev 1 incident pauses matches.**
- **Exercises:** run a tabletop before pilot 1 and after major changes. Hold a post-incident review within 10 business days.

The pilot stopping rules (plan v3 §2f) overlap with incidents: any exposure of individual financial data, or unauthorised disclosure of individual data to employer staff outside authorised payroll roles, pauses enrolment or matches. More than 2% wrong award lines in a cycle does the same. Detail is in [07-pilot-and-analytics.md](07-pilot-and-analytics.md).

```mermaid
sequenceDiagram
    autonumber
    participant MON as Monitoring and alerts
    participant TL as Technical founder, incident lead
    participant CL as Commercial founder, comms
    participant CO as Counsel and grievance officer
    participant SYS as Platform
    participant CERT as CERT-In
    participant DPB as Data Protection Board
    participant EMPC as Employer DPA contacts
    participant USR as Affected users

    MON->>TL: Alert or report received
    TL->>TL: Triage within 1 hour, set severity
    alt Sev 1, financial data exposed or wrong payouts
        TL->>SYS: Pause matches and block next file
    else Sev 2, privacy wall breach or vendor incident
        TL->>SYS: Revoke access, rotate keys if needed
    else Sev 3, availability
        TL->>SYS: Restore service, protect payday and file windows
    end
    TL->>SYS: Contain and assess, preserve audit evidence
    TL->>CO: Reportability assessment for every incident, any severity
    CO->>CO: Check CERT-In, DPDP Board, affected-user and DPA criteria
    opt CERT-In reportable
        CO->>CERT: Report within window, believed 6 hours, to verify
    end
    opt DPDP notification required
        CO->>DPB: Notify as DPDP Rules require, to verify
        CL->>USR: Notify affected users in plain language
    end
    opt DPA criteria met
        CL->>EMPC: Notify per DPA
    end
    TL->>CL: Post-incident review within 10 business days
```

---

## 10. Backup erasure

From plan v3 §2d: deleted records leave the backups when those backups expire after 35 days. Any restore replays the deletion log before the system goes live. Backups use separate keys and stay in India. Coverage per store (Proposed): operational DB and ledger, evidence, research, analytics and waiting list are backed up; the audit store relies on native write-once durability; the tester bucket is not backed up. Payment-state records also have point-in-time recovery with near-zero RPO, and after any restore file generation stays blocked until reconciliation against the employer's status records and bank references passes (see [04-architecture.md](04-architecture.md) §9). Account erasure completes within 30 days of a deletion request in live systems; the 35-day backup window means a deleted record can survive in backups for up to that period, which the privacy notice should state (Proposed). G-L3 owns whether this meets the erasure duty **[assumption — verify]**.

What erasure does not remove, by design:
- extracted values and keyed hashes that stay with the ledger (plan v3 §2b), needed for money records and dedupe;
- audit events, which carry no direct identifiers but are still personal data and are kept for their stated period;
- employer-side records the law requires, and bank-side beneficiary records outside our control **[assumption — verify]** (counsel and employer finance, 0.6 workshops).

---

## 11. Privacy-by-design controls

| Control | What it does | Plan basis |
|---|---|---|
| Separate consents | Terms, sponsorship sharing, research, notifications are four separate consents, each withdrawable | §3 |
| "What your employer sees and never sees" | Screen before enrolment, setting out the wall | §3 |
| Fixed employer report | Counts only, minimum cell 25, complementary suppression, differencing protection (§11.1) | §2d, §2f; G-L3 |
| Pseudonymous IDs treated as personal data | Audit logs, research data, backups | §2d |
| Research key separation | Linking key held by a data steward; controlled workspace; only reviewed aggregate outputs leave; no row-level download | §2d |
| Analytics minimisation | First-party, India, pseudonymous; no amounts, names, goal names or arm; goal events (`goal_created`, `goal_reached`, `goal_archived`) carry type only; eligibility events carry no reason; award-derived data only in ledger and research roles | Proposed |
| Quiet hours | At most 3 nudges a week and quiet hours, with times to be decided | §3 |
| No free text to models | No free-form AI; scripted coach | §2c, §3 |
| Counterparties never extracted | Viewer masks counterparty names where the format allows | §2b, §2d |
| Generic notifications | Lock-screen nudge with no amount and no goal name; push and email with no amounts or names; SMS only for login codes | §2d, §3 |
| No ad SDKs | No third-party trackers in the app | §4 |
| Minimal payroll files | Beneficiary references, not account numbers | §2d |
| 18+ gating | Age check at sign-up | §3; exploration summary §6 |
| Voluntary sponsorship | Kept outside performance or management processes; pressure-to-enrol reports are a stopping rule | Exploration summary §7; plan v3 §2f |

### 11.1 Employer report schema

The employer report uses a fixed schema defined before build, set out in [04-architecture.md](04-architecture.md) §4.7: fixed cohorts and monthly buckets, counts only (the programme-level award total goes only to the Payroll approver), minimum cell 25 plus complementary suppression, no ad-hoc filters or overlapping cuts, month-on-month differencing protection, and derivability tests in CI. Its final controls are a G-L3 requirement, not optional. Pay-band results are pooled across employers (plan v3 §2f).

### 11.2 Research withdrawal

**Proposed default, to be decided by the ethics committee and G-L3; uncertain.**
- Withdrawal stops all future research collection and use.
- Data already collected stays in the pseudonymised research set only if the consent said so and the ethics committee approves; otherwise it is deleted and the linking key destroyed.
- The participation payment becomes due at T_3 to arm-A participants still randomised and not withdrawn on that date. Paying arm A only is the default pending G-S and final registration; paying all arms is the alternative. A participant who withdraws before T_3 is not paid. A participant who leaves the employer before T_3 without withdrawing is paid in final settlement.
- Leaving the employer is not withdrawal from the research.

Consent copy, the ledger state model, support scripts and retention jobs all use this same rule.

**Role hypothesis for G-L3** (plan v3 §2c). Counsel decides; DPDP may allow joint fiduciaries **[assumption — verify]** (G-L3).

| Purpose | Our likely role |
|---|---|
| Account, coaching, reminders, support, security | Fiduciary |
| Eligibility and match calculation (the employer sets the rules, we set the means) | Fiduciary or joint fiduciary |
| Match file, beneficiary set-up and payment | We disclose with consent; the employer is fiduciary for payroll and its bank records |
| Aggregate reports | Fiduciary, producing the fixed suppressed report |
| Research | Fiduciary, possibly jointly with the reviewing institution |
| G-V tester panel | Fiduciary, under the tester protocol |

---

## 12. Compliance mapping

Every row is a question for counsel, not a conclusion. No signed opinion exists yet. Gates are due at W10 (G-L1, G-L2, G-L3), with the tester protocol approved by W4 (plan v3 §1).

| Area | What we believe applies | How the product responds | Status | Owning gate |
|---|---|---|---|---|
| DPDP Act and Rules | The DPDP Act and Rules as in force govern our processing of employee data **[assumption — verify]** | Consent screens, layered notice, separate consents, role table, retention schedule, deletion jobs, masking, 18+ gating | Dates, duties and breach timelines to verify | G-L3 |
| Consent in employment | The basis for processing employee data, including consent given in an employment setting, needs counsel's view **[assumption — verify]** | Sponsorship voluntary; "What your employer sees" screen; stopping rule on pressure to enrol | Open | G-L3 |
| Joint fiduciaries | DPDP may allow joint fiduciaries **[assumption — verify]** | Role hypothesis table; DPA roles per purpose | Open | G-L3 |
| Third-party data in statements | Counterparty names are third-party personal data **[assumption — verify]** | Never extracted; masked where possible; tester redaction | Open | G-L3 |
| Pseudonymous and research data | Treated as personal data unless counsel concludes otherwise **[assumption — verify]** | Key separation; no row-level download; retention limits | Open | G-L3 |
| Cross-border processing | Vendors processing outside India (push services) need review **[assumption — verify]** | Generic content only; India-required vendors elsewhere | Open | G-L3 |
| IT Act and SPDI Rules | Apply to the extent they still apply alongside DPDP **[assumption — verify]** | Field encryption, access control, security baseline | Open | G-L3 |
| CERT-In directions | Reportable incidents within a window believed to be 6 hours; log retention minimum believed to be 180 days **[assumption — verify]** | Incident plan; audit logs kept at least 1 year | Open | G-L3 |
| SEBI adviser boundary | Goal-based savings coaching that touches no securities falls outside SEBI's adviser rules **[assumption — verify]** | SEBI coaching matrix, including the "Goal types" row: cash savings goals only; investment, insurance and loan goals, or any product or scheme named for a goal, are red; scripted coach; no product names; locked copy library; no-advice warranty | Open | G-L1 |
| SEBI IA and RA boundary for growth content | The growth lessons, on-device calculators and ready-to-grow hand-off stay outside SEBI's investment-adviser and research-analyst rules, and comply with any rules on associating with unregistered entities **[assumption — verify]** | §2c "Growing money" row: facts and user-entered-rate calculators are green; labelled example rates and amount suggestions from the user's own data are amber; naming or ranking any fund, bank, platform or scheme, recommending an allocation, links, referrals, commissions and tracking external investments are red. Covenant unchanged; no platform named or linked; pilot hold-back of ready-to-grow prompts until after T_3 | Open | G-L1 |
| Account Aggregator (Phase 4, and pilot verification) | Only regulated financial-information users (FIUs) can receive AA data, so access must come through a regulated partner **[assumption — verify]** | AA via a regulated FIU partner only, with user consent; no SMS reading, no screen scraping; a licence of our own is a later option, not decided; AA for pilot verification is decided (2026-12-21) but goes live only if a partner is contracted by G-V, counsel and the statistician agree, and AA passes the evidence test | Open | Counsel, before any AA work (plan v3 §2g); Phase 4 regulatory opinion |
| Investment display (Phase 4) | Showing the user's own holdings read-only, with factual labels, isn't advice **[assumption — verify]** | §2c "Investment display" row: read-only, factual labels; summaries such as "x% in equity" are amber; naming, ranking or recommending a holding, fund or platform, and buy or sell suggestions, are red | Open | G-L1 (Phase 4 gate) |
| Wellness score (Phase 4) | A transparent 0–100 score with a published formula and generic ways to raise it stays outside advice and credit-information rules **[assumption — verify]** | §2c "Wellness score" row: published formula; never called or presented as a credit score; no product recommendation tied to the score; weighting from the user's own risk data is amber | Open | G-L1 (Phase 4 gate) |
| RBI | Whether any route, the UPI hand-off, account checks, payouts or the participant-funding mechanism needs RBI authorisation **[assumption — verify]** | We never hold or pool money; no wallet; P-Bank pays from the employer's bank; we never see a bank or UPI PIN or OTP | Open | G-L1 |
| Online Gaming Act 2025 | Bans online money games of chance or skill and payment processing for them (source S5, verified); how it applies is for counsel **[assumption — verify]** | No chance-based mechanics; no coins, vouchers or lotteries; streaks without loss alerts | Scope verified; application open | G-L1 |
| Lottery, prize-chit and deposit laws | No issue expected **[assumption — verify]** | No chance, no pooling, no deposits taken | Open | G-L1 |
| Dark-patterns guidelines (2023) | Nudges must be checked against them **[assumption — verify]** | At most 3 nudges a week; quiet hours; [Skip] always offered; no loss alerts; withdrawals never questioned | Open | G-L1 |
| Permitted marketing claims | Counsel fixes a schedule of permitted claims **[assumption — verify]** | No efficacy or "verified" claims until gates allow | Open | G-L1 |
| Tax and employment treatment | Tax character and TDS of match, starter and participation payments; PF, gratuity and bonus treatment; whether awards may lapse **[assumption — verify]** | Show gross; expected net only from payroll; `lapsed` only if G-L2 permits | Open | G-L2 |
| Banking record retention | Bank-side beneficiary records kept as banking law requires **[assumption — verify]** | Employer deactivation duty and confirmation | Open | Counsel and employer finance, 0.6 workshops (plan v3 §2g); informs G-L2 |
| DLT registration for SMS | Needed for login-code SMS **[assumption — verify]** | SMS only for login codes | Open | Technical founder, step 0.10 (plan v3 §2g) |
| App-store finance policies | May restrict a flow **[assumption — verify]** | Feasibility check before G0 | Open | Step 0.10 (not a legal gate) |
| Account Aggregator | Data goes only to regulated entities (exploration summary §6) **[assumption — verify]** | Pilot verification only, through a regulated partner and subject to the G-V conditions; aggregation waits for Phase 4 | Open | Counsel, before any AA work |

Note on the last four rows: plan v3 §2g assigns bank-side retention, DLT, app-store and Account Aggregator checks to owners rather than to G-L1, G-L2 or G-L3. They are listed here for completeness.

**Covenant.** The board policy adopts the covenant word for word: revenue comes only from transparent employer or consumer service fees, with no sale of user data or attention and no lending, investment, insurance, adviser-referral or spending-linked commission (plan v3 §1 step 0.1). This removes the commercial incentive for most of the threats to the SEBI boundary and to privacy.

---

## 12a. Phase 4 privacy and security uplift (Proposed)

Phase 4 (the all-in-one platform: aggregated balances, expenses, read-only investments, the wellness score and on-track plans across accounts) is built only after Phase 3 says Go and has no fixed scope or budget (plan v3 all-in-one vision amendment). Aggregation multiplies privacy and breach impact (plan v3 risk 16). Everything below is **Proposed (not yet decided)**; the product picture is in [09-vision-and-platform.md](09-vision-and-platform.md) and the architecture direction in [04-architecture.md](04-architecture.md) §13.

- **DPIA** for aggregated data before any build, owned with privacy counsel (a Phase 4 gate).
- **AA consent records.** Every consent artefact (purpose, data types, accounts, frequency, duration) is stored, shown to the user, revocable in the app, and logged in the audit store. Revocation stops fetches and triggers deletion of data no longer covered.
- **Minimisation.** Fetch only the data types and date ranges each feature needs; keep derived values (categories, score inputs) rather than raw transactions where possible; set a retention period per data type; never fetch for an employer purpose.
- **Encryption scope.** A separate encrypted aggregated-data store in India with its own keys; field encryption for account identifiers, transaction narrations and holdings; a review of key separation and backup coverage as part of the uplift.
- **Re-run VAPT** on the Phase 4 release, with no open high or critical finding before launch, plus a threat-model refresh (AA partner compromise, consent replay, data over-fetch).
- **Employer wall extended.** No employer role ever sees any aggregated data: balances, transactions, expenses, holdings, wellness score or on-track status. Employer reports stay on the fixed suppressed schema and gain no aggregated measures without a new G-L3 decision.
- **No transaction data in analytics or models.** Analytics carry event types only, with no amounts, merchants or categories per person. Expense categorisation is rules-based; no transaction data, narration or holding is sent to any model.
- **Covenant.** No data sales, no commissions, no ads. Revenue is employer fees and, from Phase 4, an optional consumer subscription.

## 13. Open decisions

- **Account-change payout policy** (§7.1): Proposed, pending G-L2 and G-L3. The hold start point (request or verification) is also open.
- **Eligibility mechanism, legal-name source and beneficiary disclosure** (§2.1, §4): Proposed; G-L3 and the contract decide.
- **Research withdrawal and when the participation payment is due** (§11.2): Proposed default; ethics committee and G-L3 decide. Uncertain.
- **Arm A only or all arms for the participation payment:** default arm A pending G-S and final registration.
- **Employer report controls** (§11.1): final controls are a G-L3 requirement.
- **HR access to an enrolment list:** not provided; any such need is a G-L3 and contract decision.
- **Data steward:** to be named at G-S.
- **Product analytics and waiting-list retention** (13 and 24 months): Proposed.
- **Audit retention maximum:** plan v3 sets at least 1 year (CERT-In minimum believed to be 180 days **[assumption — verify]**) but no maximum.
- **Backups versus 30-day erasure:** G-L3 to confirm the 35-day backup tail is acceptable.
- **Console role split** (§2.3) and **quiet-hour times:** not decided.
- **Goal data (Proposed):** whether G-L3 treats goal names as potentially sensitive data needing extra notice; whether support may ever see goal names to resolve a ticket (the default is no); whether a user's data download includes goal history.
- **Employer goal counts:** whether "goals reached" counts can be shown at all under the fixed report schema without derivability risk; G-L3 decides.
- **Phase 4 (Proposed):** the AA partner and FIU route **[assumption — verify]**; the DPIA outcome; retention per aggregated data type; whether aggregated data lives in a physically separate database; G-L1 sign-off on the investment display and wellness score; and, needed before the pilot rather than Phase 4, privacy review of AA balances for pilot verification (data map, consent notice, retention).
- **Goal on-track view:** confirmed as in-app only with no alerts; whether it may later use aggregated accounts is a Phase 4 decision.
- **Growth content:** G-L1 to confirm the IA and RA boundary and which amber items (labelled example rates, amount suggestions) may ship **[assumption — verify]**; the ready-to-grow unlock rule (verified AB at the last accepted cutoff covering 1 month of essential costs) is Proposed for the product founder and G-L1; whether crash reports could capture calculator inputs (Proposed: calculator screens excluded from crash breadcrumbs).
