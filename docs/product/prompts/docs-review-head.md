DOCUMENTATION REVIEW (product docs, not code). Cite file and section heading (no path:line needed). Severity
blocker/major/minor/nit. Each finding needs what is wrong, why it matters, and the exact fix. Say "uncertain" where you are.

This is a standalone personal venture (ignore any GiftBrandz context in the shared instructions). Below are the APPROVED
plan v3 (the source of truth) and nine product docs written from it by four separate writers. Review the docs for:
1. Contradictions with plan v3: numbers, rules, states, gates, roles, routes (P-Bank / P-Slip / P-Provider), arms, the
   high-water-mark rule and worked examples, the decision rule, the covenant wording.
2. Contradictions BETWEEN the docs (e.g. architecture entities vs ledger states vs journeys vs analytics events).
3. Things presented as decided that plan v3 leaves open, and that are not labelled "Proposed (not yet decided)".
4. Legal/regulatory claims stated as fact without the **[assumption — verify]** tag.
5. Diagram logic: does each Mermaid diagram say the same thing as the text (they all parse; check meaning, not syntax).
6. Gaps a new engineer, designer or employer security reviewer would hit when using these docs.
7. Privacy leaks in the designs (amounts or names in analytics/logs/notifications, employer seeing individual data).

Don't re-review plan v3 itself except where a doc exposes a defect in it.
End with an ordered list of fixes, then `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
