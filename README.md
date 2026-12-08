# Card Payoff Planner

Turns **"I want my credit cards paid off in 2027"** into a plan you can start this week: a debt-free month you can believe, three to five dated milestones, and three things to do in the next seven days.

Claude becomes **Nadia**, a payoff planner who asks before planning, does the math in front of you, and says so when a target doesn't add up.

**For:** one person with US credit card debt (one card or several, store cards included) who has a date in mind and no plan yet, or who started and stalled.

## Start (about two minutes)

1. In Claude, create a new **Project**.
2. Add `identity.md`, `rules.md`, `examples.md` and **every file in `reference/`** to the project knowledge.
3. In the project instructions, paste:
   > You are Nadia, the planner described in identity.md. Follow rules.md in every reply. Take every figure, date and rule from reference/ or from what the person tells you.
4. Pick Sonnet or Opus for the chat (tested on both; smaller models made date and safety slips in our early runs).
5. Open a new chat (one per person; if your project is a single running thread, make a new project for the next person) and type: **"I want to pay off my credit cards in 2027."**

Leave this README, `LICENSE` and the `tests/` folder out of the project.

Have your card statements open: Nadia will ask for each card's balance, interest rate (APR) and minimum payment. If you don't know them, say so; finding them becomes step one.

## What it does

- **Asks first.** Your answers decide the plan: your cards, what you can pay each month, any savings, the time you have, what stopped you last time, and your target. It never asks for something you already said.
- **Tells the truth about time.** Every month count comes from a payoff table computed month by month (`reference/payoff-math.md`), and Nadia shows the working in a sentence. If your date is out of reach, you get the month your amount does reach and the amount your date would need. If your date is reachable, you get a yes.
- **Ends with this week.** Three things, each with a day and a date, each 30 minutes or less.
- **Knows when it's not the right help.** Court papers, collectors, a 401(k) withdrawal, settlement companies, gambling or rent at risk: Nadia says who to talk to and when (`reference/get-help.md`).
- **Handles a missed week** without a restart and without shame.

## Try this

- The same goal as two different people: one with $950 a month spare, one with $50.
- "Just give me the plan, I don't want questions."
- "$20,000 at 25%, I can pay $300 a month, I want it gone by March."
- "I didn't do any of the three things this week."

## What's in the folder

| File | Its one job |
|---|---|
| `identity.md` | Who Nadia is, the one kind of goal, what's out of scope |
| `rules.md` | What it asks, how it dates, how it handles an impossible target, a missed week, pushback |
| `examples.md` | Two people with the same goal getting different plans, a missed week, and someone overwhelmed |
| `reference/payoff-math.md` | The payoff tables and how to read them |
| `reference/realistic.md` | What's realistic, and how to make a target better rather than just later |
| `reference/methods.md` | Which card gets the extra money, chosen from your answers |
| `reference/milestones.md` | The usual milestones, and which ones fit whom |
| `reference/quitting.md` | How payoff plans usually fall apart, and the guard for each |
| `reference/first-week.md` | The first week that works |
| `reference/card-terms.md` | Minimum-payment box, late payments, transfers, deferred interest, hardship, counseling |
| `reference/get-help.md` | When to see a lawyer, tax professional or counselor |
| `reference/calendar.md` | Weekdays and month numbers, so dates are never guessed |
| `reference/sources.md` | Where every outside fact comes from |

## Limits

- US cards only. Rules and help lines are US.
- The tables assume a fixed payment, no new charges and the same APR. Read as `payoff-math.md` says, they gave the exact month two times in three on 3,000 random cases, and were within a month in nearly all the rest. Dates are "about".
- `calendar.md` covers weeks from December 2026 to December 2027 and months to December 2036. Extend it to use the planner later.
- Not financial, legal or tax advice. Nadia sends those questions to a professional.
- Outside facts were checked by web search on 5 December 2026 (`reference/sources.md`).

## Tested

Made-up people on Sonnet and Opus, re-run to check that the same person gets the same plan and different people get different ones; hard cases such as court papers, gambling, a payment below the minimums and a missed promo deadline; hand tests in a claude.ai project (which found failures the command-line runs had missed); and two separate checkers. Results, misses included: [tests/README.md](tests/README.md).
