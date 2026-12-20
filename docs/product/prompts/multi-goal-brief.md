# Change brief: from emergency-fund builder to goal-based savings builder (binding)

The founder clarified on 2026-12-21 that Finance 101 builds savings for **each goal a user has**. It is not only an emergency-fund builder. Plan v3 now opens with a "multi-goal" amendment block, and §2b, §2c (matrix), §3 item 2 and §6 have also been amended. Re-read those before editing.

## Decisions to reflect

1. **One nominated account, many goal jars.** Goals are labels in the app, and the user allocates the account balance across them. The allocation is declared by the user and is never verified. Unallocated money is shown as "unallocated". There is still one bank statement a month per participant.
2. **The match applies to all goals.** It is paid on total account growth above H, with the same ₹500 cap per cycle. The employer funds saving, not specific purchases, and the match is never split by goal.
3. **The Emergency jar comes first, but only as a suggestion.** The app creates an Emergency jar by default, and the coach suggests a 1-month buffer before other goals. Users can create any goals, in any order.
4. **Spending a goal's money counts as success.** When a user marks a goal as reached, the app celebrates it as a completed goal. This is user-declared, never questioned, and never claws back a match.
5. **H resets every programme year.** At each annual renewal, H resets to the adjusted balance at the previous programme year's last accepted cutoff, so the new year's first cutoff earns normally on growth since then (clarified 2026-12-21). This lets someone who spent a goal earn again on new saving. The 3-cycle pilot sits inside one programme year, so it is unaffected. All the worked examples stay valid. Add one example of a goal spend followed by saving in the next programme year.
6. **Goals are cash savings goals only,** named by the user: a phone, fees, travel, a festival, a wedding, and so on. Investment, insurance and loan goals are not allowed (red in the matrix). The matrix has a new "Goal types" row.
7. **The research outcome is unchanged.** It is total adjusted-balance growth in the nominated account (§2f). Goal-level data is exploratory only.

## How to apply

- **Reframe the vision, problem, positioning and copy.** "Save for every goal, with your employer adding to it", with the emergency buffer as the sensible first goal. Don't call the product an "emergency-fund coach". Keep the emergency-fund story where it explains safety, or the employer's wellbeing reason to pay.
- **The data model is Proposed:**
  - a `Goal` entity, with participant, name, type (emergency or custom), target, optional date, status (active, reached or archived) and timestamps;
  - a `GoalAllocation`, recording user-declared amounts per goal;
  - the existing account-level AB and H, plus `programme_year` on H.
  Goal names are free text written by the user. Treat them as personal data, keep them out of analytics, never send them to the employer, and never send them to any model.
- **Analytics (Proposed):** a `goal_created` event (type only, never the name), `goal_reached` and `goal_archived`. A KPI for "goals reached per participant" sits alongside the existing ones. No amounts.
- **Employer reports** may show counts of goals reached, but only as suppressed totals. They never show goal names or types per person.
- **Notifications** stay generic. Never put a goal name or amount on the lock screen.

## Rules

- Edit only the files you own.
- Keep the plan v3 numbers exact.
- Keep the **[assumption — verify]** tags.
- Keep the Mermaid diagrams parseable: quoted labels, alphanumeric IDs, no HTML. Update any diagram that says "emergency fund" when it means the account or the product.
- Don't mention agents or models. Don't run git.
- Add to each file's "Open decisions" anything new that this change raises.
