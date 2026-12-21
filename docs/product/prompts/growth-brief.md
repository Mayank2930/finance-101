# Change brief: helping users grow their money (binding)

On 2026-12-21 the founder decided that Finance 101 should help users **grow** their money, not only save it in jars. Plan v3 now has an "Amendment 2026-12-21 (growing money)" block after the multi-goal block. It also changes the §2c matrix (a new "Growing money" row), §3 items 8, 8a and 8b, the risk register (risk 15) and §6 (a new "Growing money" row). Re-read those before editing.

## Decisions to reflect
1. **Teach, give tools and hand off. Never advise or sell.** All three ship in the MVP.
   - **Growth lessons.** Topics: inflation, interest, compounding, FDs and RDs, mutual funds and SIPs, risk and time horizon, and how to check that a platform or adviser is SEBI-registered. They state facts, carry a date and are reviewed by counsel. They name no product, fund, bank or platform.
   - **Calculators,** run on the device:
     - what inflation does to a sum;
     - compounding and SIP growth;
     - how much a goal needs by its date.
     The user enters the rates. Any example rate is labelled as an illustration, not a forecast.
   - **"Ready to grow" path.** It unlocks once the user's own 1-month buffer exists. The checklist covers: buffer in place, goals funded, risk understood, and choosing a regulated platform yourself. We never link to, refer users to or name a platform.
2. **The covenant is unchanged.** No commissions, referrals or product placement. Being conflict-free is part of the pitch.
3. **Investing sits outside the match.** Moving money out to invest counts as a withdrawal. It is never questioned, it never claws back a match, and it earns nothing. Investment goals stay red. We don't track holdings held elsewhere.
4. **Pilot protection.** Every arm gets the lessons and calculators equally. The ready-to-grow prompts stay off for research participants until after T_3. The registration discloses this, and the statistician confirms it at G-S.
5. **Regulation.** G-L1 must confirm that this stays outside SEBI's investment-adviser and research-analyst rules **[assumption — verify]**. The matrix row "Growing money" sets the line between green, amber and red.
6. **Build.** This adds about 1 build week, roughly ₹3 lakh, covered by the 20% contingency. The named team's estimate must include it.

## How to apply
- **Vision and USP:** "save for every goal, then learn to grow it, with your employer adding to your savings". Growth help has no conflicts of interest.
- **Features (Proposed details):**
  - G-Learn (growth lessons)
  - G-Calc (three calculators)
  - G-Ready (the ready-to-grow checklist and unlock)
  Each needs acceptance criteria, including no product names, user-entered rates, the illustration label and the pilot hold-back.
- **Data and privacy:** calculator inputs stay on the device and are never sent to us (Proposed). Analytics may record `growth_lesson_completed`, `calculator_used` (type only) and `ready_to_grow_unlocked` / `viewed`, with no amounts or rates.
- **Copy rules:**
  - Never "you should invest" or "best fund".
  - No return promises.
  - Always "past returns don't guarantee future returns" where returns appear.
  - Always "check the platform is SEBI-registered".
- **Ledger:** money moved out to invest is an ordinary withdrawal (no rule change).
- **Pilot:** the hold-back of ready-to-grow until after T_3, and the growth events as exploratory outcomes.
- **Roadmap:**
  - a decision-log row;
  - risk 15;
  - the extra build week (within the contingency);
  - G-L1 scope now includes growth content;
  - an exploratory later item: fee-only advice (SEBI registration) after the pilot, as Proposed only and not decided.

## Rules
- Edit only your own files.
- Keep plan numbers exact and keep the **[assumption — verify]** tags.
- Mermaid must parse: quoted labels, alphanumeric IDs, no HTML.
- Don't mention agents or models. Don't run git.
- Add anything new to each file's "Open decisions".
