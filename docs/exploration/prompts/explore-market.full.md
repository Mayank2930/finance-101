You are the MARKET & UX explorer. Read the product brief below, then produce a teardown report in Markdown.

1. **Landscape table** — 12–18 apps across: India (e.g. Jupiter, Fi, INDmoney, ET Money, Groww, Jar, Fello, Deciml,
   CRED, Paytm/PhonePe savings features, Axio/Walnut, Money View, Spendee-like trackers) and global benchmarks (e.g. YNAB,
   Monzo pots/round-ups, Revolut vaults, Cleo, Qapital, Acorns, Digit/Oportun, Copilot, Rocket Money, Plum, Mint (shut)).
   Columns: what it does for saving, core mechanic, monetisation, status (active / pivoted / shut, with confidence).
2. **Ease-of-use teardown** — for the 6–8 most relevant apps: onboarding steps & time-to-first-value, how data gets in
   (manual / SMS parsing / AA / bank link), the one interaction users repeat, what users praise and what they complain
   about (churn reasons). Be concrete.
3. **Patterns that work** and **anti-patterns** (e.g. manual expense entry fatigue, guilt-based nudges, streak burnout,
   dark patterns pushing credit/investment products).
4. **Why apps in this space failed or pivoted** (Mint, Walnut, Fi, etc.) — lessons for us.
5. **White space**: underserved users or jobs-to-be-done nobody does well in India.
6. Open questions for the founders.

Keep it under ~1,800 words. Tables welcome.

# Product brief (shared context for all agents)

This task is PRODUCT RESEARCH, not code. There are no repo files to read for it; the `path:line` rule does not apply.
Ignore the GiftBrandz codebase except where the request mentions it. Work from your own knowledge; there is no web access.
Mark each claim as **known** (you're confident it was true as of your knowledge) or **inferred/unsure**, and flag
anything that may have changed recently (apps shut down, pivoted, regulations changed).

## What we're building
A "Personal Finance 101" assistant whose single goal is to help ordinary users **save more**. Conversational (AI) +
lightweight app. Exploration phase only: decide features, learn from other apps' ease of use, find a USP, and design
a reward system that helps users hit financial goals.

## Working assumptions (the user may overturn these)
- Primary market: **India** (INR, UPI, salaried + gig workers, first-time earners aged ~21–35). Note where a global
  angle changes things.
- Mobile-first; WhatsApp is a candidate channel.
- The team also runs **GiftBrandz**, a gift-card / digital-rewards platform (brand e-gift vouchers, corporate rewards
  programs). Rewards could be redeemed as brand gift cards through it — evaluate this honestly as a possible edge,
  including where it conflicts with the savings goal (rewarding saving with spending vouchers).
- Regulatory guardrails to respect: no personalized investment advice without SEBI RIA registration; RBI rules on
  holding customer money / wallets / Account Aggregator (AA) consent; DPDP Act 2023 for personal data; India's 2025
  online-gaming law and lottery rules for anything prize-linked or chance-based.
