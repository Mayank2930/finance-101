# Change brief: the all-in-one vision (binding)

On 2026-12-21 the founder set the long-term vision. Finance 101 becomes each user's **all-in-one personal-finance app**. Plan v3 now has an "Amendment 2026-12-21 (all-in-one vision)" block after the growth block. It also changed the §2c matrix (two new rows, "Investment display" and "Wellness score", plus a Phase 4 note in the Growing money row), §3 item 2 (goal timelines and the on-track view), risk 16 and a §6 "All-in-one vision" row. Re-read those before editing.

## Decisions to reflect
1. **Savings is the wedge.** Phases 0–3 are unchanged. The all-in-one platform is **Phase 4**, built only after Phase 3 says Go.
2. **What Phase 4 adds:**
   - aggregated bank balances;
   - expense tracking, using categorised transactions from AA data;
   - a read-only view of the user's own investments;
   - a transparent wellness score from 0 to 100;
   - goal timelines and on-track plans across all of the user's accounts.
3. **Data source.** Data comes from the Account Aggregator (AA) network through a regulated partner, with the user's consent. Only regulated FIUs can receive AA data **[assumption — verify]**. We never read SMS or scrape screens. A licence of our own is a later option and has not been decided.
4. **The wellness score.**
   - Its formula is published, and it never claims to be a credit score.
   - Its inputs are months of emergency cover, savings rate, debt-to-income, goal progress and protection basics.
   - The ways to raise it are generic.
   - It never comes with product recommendations.
5. **Investments are shown read-only.** Naming, ranking or recommending a holding is red. G-L1 must confirm this before Phase 4.
6. **The MVP gains goal timelines.** Each goal can have an optional target date and shows "on track", "behind" or "ahead", worked out from the user's own recent saving. This shows in the app only and never as an alert.
7. **The covenant is unchanged.** No data sales, no commissions, no ads. Revenue is employer fees plus an optional consumer subscription from Phase 4.
8. **Early option, not decided: AA for verification.** If an AA partner can be contracted by G-V, verified AA balances could replace statement uploads for consenting pilot users. The founders decide at G-V, with counsel and the statistician.
9. **Phase 4 gates:**
   - an AA partner contract and a regulatory opinion;
   - a DPIA for the aggregated data;
   - a security uplift;
   - consumer-tier pricing;
   - G-L1 sign-off on the investment display and the wellness score.

   Phase 4 has no fixed scope or budget yet.

## Rules
- Edit only your own files. Keep the plan numbers exact and the **[assumption — verify]** tags.
- Mermaid must parse: quote labels, keep IDs alphanumeric, no HTML.
- Don't mention agents or models, and don't run git.
- Describe Phase 4 detail as **Proposed** and point to `09-vision-and-platform.md` for the full picture rather than duplicating it.
- Add anything new to each file's "Open decisions".
