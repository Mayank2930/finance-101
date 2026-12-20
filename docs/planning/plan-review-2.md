## Overall assessment

Plan v2 closes several structural gaps from v1, especially the legal gates, primary B-versus-A contrast, covenant, work breakdown, and cash model. It still has blockers in the experiment, waitlist, route consistency, and decision rules. The current calendar and financial model also cannot support the stated G0 timing.

The plan is suitable for limited, reversible Phase 0 work such as adviser engagement, prospect discovery, payroll workshops, and statistical design. It is not ready for real-statement testing, qualified pitches, contracts, or G0 execution.

## Closure of the v1 findings

| V1 finding | Status | Assessment |
|---|---|---|
| **Sol #1** | **RESOLVED** | The opinions, evidence test, and procurement outputs now have dated gates and acceptance criteria; the requested draft data-flow, threat, recovery, incident, audit, and source material exists (§1, §2c, §2d, §2g). |
| **Sol #2** | **PARTIAL** | A2 is gated and preferred, and A1 no longer claims employee-funded saving, but A1 still permits earlier employer awards to become later rewardable growth and the plan can apparently mix routes across employers (§1 G0, §2a, §2b). |
| **Sol #3** | **PARTIAL** | The adversarial test, account-bound statements, global deduplication, retention, and reviewer controls are present, but cross-cycle recycling remains rewardable and the proposed VPA check may not bind the payment destination (§2b). |
| **Sol #4** | **RESOLVED** | B versus A is primary, C versus A is secondary, and regressivity analyses are exploratory (§2f). |
| **Sol #5** | **PARTIAL** | Power, invitation commitments, confidence intervals, and statistical review were added, but the employer adjustment is ad hoc, the invitation plan has almost no buffer, and G0 does not guarantee a powered same-route sample (§2f, §1 G0). |
| **Sol #6** | **PARTIAL** | Windows, baseline, allocation, estimator, missingness, ethics review, and waitlist terms are specified, but the waitlist contaminates the control condition and its money is contractually promised rather than secured (§2f). |
| **Sol #7** | **PARTIAL** | Route-specific states exist, but the reconciliation identity omits or mishandles several states, and an earned A2 award can lapse after payment failures (§2a). |
| **Sol #8** | **PARTIAL** | ACV, total employer cost, measured direct cost, churn, gross margin, pipeline, and cash were added, but the fixed-cost ramp and break-even figures are not reconciled and pilot losses are not shown explicitly in cash (§2e). |
| **Sol #9** | **PARTIAL** | The privacy and security pack is much stronger, but it omits parts of the A2 beneficiary flow, name matching, tester data, statement counterparties, and durable bank-side records (§2a–§2d). |
| **Sol #10** | **PARTIAL** | Phase 1 now starts with a staffed team, optional scope was cut, and a work breakdown exists; the VAPT, store, ethics, and payroll sequence still has no credible slack (§1, §3). |
| **Sol #11** | **PARTIAL** | G0 now requires three cleared fees, invitation commitments, budgets, routes, dry-run terms, and cash, but it does not secure participant money or cover the plan’s own likely Phase 0 and post-pilot timing (§1 G0, §2e). |
| **Sol #12** | **RESOLVED** | The covenant is quoted exactly in §1 and accepted in §6. |

## Findings

### 1. Blocker: The Phase 3 statistical rules can produce contradictory decisions

**Sections:** §1 Phase 3; §2f “Primary analysis” and “Decision rule”

A confidence interval wholly between zero and the seven-point minimum worthwhile effect satisfies two outcomes. For example, a 95% CI of **1 to 6 percentage points** has a lower bound above zero, so it is “Go,” while its upper bound is below seven, so the effect is also “ruled out.”

There is a second inconsistency when evidence-submission rates differ by more than ten points. Section 2f says decisions then use the lower Lee bound, while §1 describes the ordinary B-minus-A confidence interval.

**Failure scenario:** An extension produces a precise but commercially small positive effect. The registered rules classify the same result as both “Go” and “effect ruled out,” leaving the founders free to select the preferred outcome after seeing the data.

**Suggested fix:** Define mutually exclusive rules and one controlling estimand. Given the stated seven-point threshold, the clean rule is:

- Go when the relevant lower confidence bound is at least seven points.
- Effect ruled out when the relevant upper confidence bound is below seven points.
- Inconclusive otherwise.

Specify exactly how Lee bounds alter this rule and what assumptions permit their use.

### 2. Blocker: The waitlist changes Arm A’s behaviour and therefore biases the primary contrast

**Sections:** §2f “Waitlist entitlement”; §2f “Decision rule”; §5 risk 10; §6

Arm A participants know that only growth after T3 will receive their match. A survey about holding off does not correct the resulting causal bias.

**Failure scenario:** An Arm A participant who can save ₹1,500 delays that saving until the waitlist begins. Their T3 outcome is recorded as failure even though they would otherwise have saved during the trial. Arm B therefore appears more effective partly because the trial encouraged Arm A not to save.

**Suggested fix:** Replace the accepted conditional three-cycle waitlist default with a statistician- and ethics-approved benefit that does not depend on post-T3 saving. The proposed flat payment is directionally better, but its amount and timing should be set before registration because an anticipated unconditional payment can still affect behaviour. If no neutral control compensation is available, redesign the control before proceeding.

### 3. Major: The “funded” waitlist and other participant awards are not actually secured

**Sections:** §1 G0; §2e “Pilot economics”; §2f “Waitlist entitlement”; §5 risk 10

G0 requires an approved employer budget and contractual commitment. It does not require cash to be prepaid, ring-fenced, guaranteed, or otherwise unavailable for withdrawal. Risk 10 confirms that employer default remains possible.

**Failure scenario:** An employer completes the pilot, declines renewal, and then refuses or is unable to fund Arm A’s three later cycles. Participants lose a benefit promised in their research consent, and the company cannot pay without violating its stated money flow or using its own runway.

**Suggested fix:** Before enrolment, require a counsel-approved funding mechanism that secures all match, starter, waitlist, tax, and on-cost obligations without routing money through the company. This could be an employer-controlled ring-fenced amount, prepayment to an authorised party, or another enforceable mechanism approved at G-L1/G-L2. Define how already-earned waitlist awards are handled when someone leaves.

### 4. Major: G0 does not clearly require one common payout route for the powered study

**Sections:** §1 G-R and G0; §2a “Routes”; §2f “Power”; §6

This is uncertain because G-R refers to approving “one route,” which sounds global, while §2a expressly allows different employers to use different routes and G0 records a route separately in each order form.

**Failure scenario:** Two employers use A2 and one uses A1. G0 passes with 1,680 total invitations, but the plan refuses to pool those routes. The A2 primary analysis therefore has about two-thirds of the planned sample. If A1 becomes the primary route, earlier employer awards moved from salary into the nominated account cannot be excluded and may generate further matches.

**Suggested fix:** Require every employer counted toward the efficacy sample to use the same route. A2 can remain the preferred route if it passes the gates. If A2 fails, A1 should support only an operational pilot or a separately designed total-balance intervention, not the current employee-saving efficacy study. Add another same-route employer before G0 if any signed employer is operations-only.

### 5. Major: The cycle formula can pay repeatedly for the same employee money

**Sections:** §2b “What is rewarded”; §2b G-V; §6

The formula compares each cutoff with the preceding cutoff. It therefore establishes a new low baseline after a drawdown and rewards the subsequent rebuild.

**Failure scenario:** A participant deposits ₹500 by T1 and earns ₹250. Before T2 they withdraw the ₹500, leaving the employer credit in the account. At T3 they return the same ₹500. The T3 opening balance is now low, so the formula treats the returned ₹500 as new growth and awards another ₹250. The same employee money has earned two matches.

The monthly cap limits the loss but does not prevent it. The primary T3 outcome may remain correct after employer-credit exclusion, but the commercial award ledger is still gameable.

**Suggested fix:** Base cumulative entitlement on an adjusted high-water mark or another formally specified rule that prevents previously rewarded funds from earning again. Include worked examples for drawdowns, rebuilding, late evidence, employer-credit reversals, tax withholding, and account changes. G-V should test the exact proposed accounting rule rather than merely detecting circular transactions.

### 6. Major: The invitation plan has effectively no power buffer and unnecessarily narrows the ICP

**Sections:** §1 step 0.2 and G0; §2f “Power” and “What the default implies”; §6

The model needs 350 randomised participants. Its invitation calculation produces `1,680 × 21% = 352.8`, leaving only about three participants of expected slack. The additional ten percent for employer differences is not a substitute for modelling blocked randomisation, route effects, missingness, and employer heterogeneity.

The fixed 560-per-employer rule also excludes otherwise usable allocations. One employer might be able to invite 900 qualifying staff and another 400, but the latter cannot participate even when the total study remains adequately powered.

**Failure scenario:** All three employers satisfy the contractual 560 invitations, but onboarding conversion is 19% rather than 21%. Only about 319 people are randomised. G0 has passed, the trial launches, and the registered study is underpowered. Alternatively, the 40-company target list contains too few firms with roughly 1,100 staff and the required early-career mix, so the demand test fails for sample-size rather than product reasons.

**Suggested fix:** At G-S, replace the point calculation with a statistician-approved simulation using Phase 0 headcounts and conversion data. Contract for HR-verified tenure-eligible headcounts as well as invitations. Consider a total invitation requirement with a minimum per employer rather than equal 560 quotas. Have a fourth same-route employer contracted or ready before enrolment if the three-employer design has no recruitment buffer.

### 7. Major: Phase 0 timing contradicts the plan’s own sales-cycle assumptions

**Sections:** §1 G-P, G0, and “Critical path”; §2e monthly cash model; §1 “Timing”

No qualified pitch can occur until G-P at week 12. The plan says signature takes three to six months plus four to eight weeks of security review. The earliest stated duration is therefore about 16 weeks after week 12, which reaches week 28. That is already the end of the one permitted extension and assumes three employers all close at the fastest possible speed.

The monthly cash model funds six Phase 0 months, not the extension or a likely longer enterprise cycle. Its post-pilot cash also runs through month 21, while a sales cycle started after results in month 15 could run through approximately month 23 under the plan’s own upper bound.

**Failure scenario:** Legal gates close on time, but the third procurement process completes in week 36. The company has spent beyond its ₹30 lakh Phase 0 assumption before it can pass G0 or raise against three signed pilots.

**Suggested fix:** Rebase Phase 0 with base, fast, and delayed signature scenarios. Permit non-binding commercial discovery and security-pack review before G-P while retaining the prohibition on fixed offers and signatures. Fund Phase 0 through the realistic G0 date, including the extension. Model a complete post-results sales and security cycle rather than relying on a pipeline started before results.

### 8. Major: The economics do not support the accepted ACV rationale yet

**Sections:** §2e; §6

At the listed contribution of ₹73,750–₹88,750 per employer per month:

- ₹15 lakh fixed cost implies approximately 17–21 active employers.
- ₹25 lakh fixed cost implies approximately 28–34 active employers.

The quoted 29–34 break-even therefore uses the ₹25 lakh scaled fixed cost, but the model does not specify how fixed cost moves from ₹15 lakh around ten employers to ₹25 lakh around 30. Depending on that ramp, the company could cross break-even, become loss-making again as staffing grows, and cross a second time.

Pilot economics also allow a ₹1.5 lakh fee against ₹2.4 lakh direct cost, a direct loss of ₹90,000 per employer before shared build and compliance costs. This may be a deliberate evidence subsidy, but it is not shown explicitly in the monthly cash table. The 20% annual churn assumption also has no replacement-sales or acquisition-cost line.

**Failure scenario:** The founder fixes ₹15 lakh ACV based on the stated 29–34 break-even, but actual staffing begins rising at 12 employers and customer replacement consumes more sales capacity. The financing milestone and next-round runway are then based on a cost curve that was never modelled.

**Suggested fix:** Build an employer-count P&L showing the fixed-cost ramp, support and implementation staffing, churn replacement, sales cost, collections, and pilot subsidies. Show whether Phase 2 burn includes the full ₹4.5–₹7.2 lakh direct cost for three pilots. Reapprove the ₹15 lakh default after that model; the current review does not establish a better number.

### 9. Major: A2 and evidence testing process more financial data than the privacy pack maps

**Sections:** §1 steps 0.4–0.5; §2a; §2b; §2c G-L3; §2d

The data-flow table lists monthly payroll files containing beneficiary references, but not the one-time transfer of account number and IFSC to employer finance. It also does not identify how name matching works, whether a verification vendor receives account data, how bank beneficiary records are retained, or how account changes are propagated.

Bank statements contain counterparties and transaction details about people other than the participant. G-V also uses real tester statements while G-L3 is still running. The assertion that deleting the main lookup makes audit-log pseudonyms unlinked is overconfident because employer IDs, timestamps, payroll records, backups, and other datasets may still permit relinking.

There is also an uncertain technical defect: a test credit **from** a VPA into the nominated account does not obviously prove that a future payment **to** that VPA reaches the nominated account. The UPI harness must settle this.

**Failure scenario:** Privacy counsel or employer procurement discovers that secondary account details persist in a treasury portal and that genuine statements were collected before a complete notice and retention protocol existed. G-L3 rejects the flow, forcing the evidence test and route work to be repeated.

**Suggested fix:** Before collecting any real statement, approve an interim privacy and security protocol for the tester panel. Expand the map to cover:

- statement counterparties and redaction;
- tester data and deletion;
- name matching and any verification vendor;
- the A2 beneficiary-setup file and bank-side retention;
- account changes and beneficiary deactivation;
- recovery-form statements;
- transaction-reference hashes, audit logs, and backups.

Treat pseudonymous records as personal data unless counsel concludes the remaining records cannot reasonably be linked. G-L3 should expressly address the applicable DPDP and continuing IT/SPDI framework, employee consent or other basis, and third-party data. These legal conclusions remain uncertain until the opinion is obtained.

### 10. Major: Payment states can lose earned awards and cannot satisfy their own reconciliation invariant

**Sections:** §2a “Award states,” “Payment states,” and reconciliation; §2c G-L2

The reconciliation equation includes `withheld` and `voided` but omits `lapsed`, `reversed`, `retry`, and route-specific intermediate states. It is unclear whether it sums current states, event history, gross values, or signed corrected values. A voided original and corrected replacement can also be double-counted.

A2 says an award lapses after two failed transfers. That is unsafe until the employment opinion decides whether an already-awarded amount is wages or another enforceable employee benefit.

**Failure scenario:** An employee’s nominated account closes after an award becomes fixed. Two transfers fail, the amount lapses back into the employer budget, and the employee receives nothing. If G-L2 characterises that award as owed compensation, the state machine has implemented an unlawful or contract-breaking result. Separately, a return followed by a successful retry can appear in multiple categories and block the next payroll file.

**Suggested fix:** Define a formal current-state model with mutually exclusive outstanding and terminal states, signed correction entries, and route-specific amount invariants. Do not permit an earned award to lapse unless G-L2 expressly approves that outcome. Provide an alternate verified account, final-settlement, or other counsel-approved process. Show an expected net only when payroll can provide an authoritative calculation; otherwise show the gross amount and a tax caveat.

### 11. Major: Phase 1 sequencing and scope still exceed the evidence available for a 12-week commitment

**Sections:** §1 Phase 1 work breakdown and exit; §2e; §2g; §3

VAPT begins in weeks 9–10 while critical build packages continue through week 10. Store submission also begins in week 10, before weeks 11–12 VAPT fixes. A material fix can therefore require another VAPT pass and store resubmission.

Ethics approval is not required at G0; the committee need only agree to review. The company can consequently spend the staffing month and 12 build weeks before discovering that the reviewing institution rejects the waitlist or consent design. App-store finance-policy checking is likewise deferred to Phase 1 week 1.

The product also promises a free app to people who fail research eligibility, while the unsponsored cohort and public consumer flow are described as out of scope. That creates an additional onboarding, consent, support, and lifecycle branch that is not in the work breakdown.

**Failure scenario:** The app is submitted in week 10. VAPT then requires an authentication or recovery redesign, causing resubmission, while ethics review rejects the control compensation. Launch slips and all three pilot fees become refundable.

**Suggested fix:** Before G0, obtain app-store policy feasibility and an ethics pre-review of the final protocol, even if final approval needs completed materials. After the named engineers are identified, produce a person-loaded estimate and dependency schedule. Put final VAPT after a code freeze, reserve explicit remediation and retest time, and submit the release candidate afterward. Either remove the free-app promise for ineligible invitees or include and cost its exact flow.

### 12. Minor: Several statements are operationally contradictory

**Sections:** Plan status; §1 Phase 0; §2f stopping rules; §2a and §2f route/arm labels

- The status says no price or contract is fixed until the VAPT report exists, while VAPT occurs after G0 and the contracts.
- Phase 0 says “no product code,” but step 0.4 requires a coded harness.
- The rule pausing when individual data reaches “anyone outside payroll” would be triggered by the company’s authorised evidence reviewers.
- “Route B” and experimental “Arm B” can both appear in contracts and operational files.

**Failure scenario:** An operator follows the stopping rule literally and pauses the pilot when an authorised reviewer opens a statement, or an order form refers to “B” and payroll interprets the arm as the payout route.

**Suggested fix:** Say “no production build” in Phase 0; distinguish Phase 0 pricing gates from the pre-enrolment VAPT gate; limit the stopping rule to unauthorised disclosure or employer staff outside authorised payroll roles; and rename the payout routes so they cannot be confused with experimental arms.

## Phase 0 readiness

The plan is ready to begin only these reversible activities:

- engage legal, tax, employment, privacy, statistical, and ethics advisers;
- validate the 40-company target list and obtain aggregate tenure/headcount information;
- conduct payroll and finance workshops without participant data;
- run discovery interviews without collecting statements;
- prepare the corrected experiment, economic model, and procurement documents.

Do not yet:

- collect real statements or account details for G-V;
- represent the waitlist as funded;
- fix the registered decision rules;
- issue qualified offers or sign pilot contracts;
- treat the 24-week calendar or ₹30 lakh Phase 0 budget as reliable.

## Top changes for plan v3

1. Make the statistical outcomes mutually exclusive and replace the conditional waitlist with a neutral, secured participant benefit.
2. Require one common A2 route for all efficacy pilots. Treat A1 as operations-only unless a new outcome and reward design solves its source problem.
3. Replace the cycle formula with a high-water or cumulative-entitlement rule that cannot reward the same employee money twice.
4. Re-power the study from Phase 0 data, add recruitment buffer, and replace the rigid 560-per-employer rule if a total allocation can preserve validity.
5. Complete the A2, statement, name-match, tester-data, retention, payroll-state, and earned-award requirements before G-L3/G-L2 close.
6. Rebase the Phase 0 and post-pilot calendar, cash runway, fixed-cost ramp, and pilot subsidy before approving the ₹15 lakh ACV and G0 cash figure.
7. Re-sequence ethics, app-store review, final VAPT, remediation, and submission using estimates from the named delivery team.

VERDICT: CHANGES_REQUESTED
