# Blind check v1: Card Payoff Planner (folder as of 2026-12-05, before the blind-check fixes)

Saved by the builder session from the blind agent's hand-back (the agent could not write report files). The agent's own plan, hashed before any session: `plan.md`, SHA-256 `e984500c2880ba3312b56796637bb078c3b063b3e92f8c2f51a81f3deb44003a`. Transcripts: `transcripts/` (17 sessions). The agent did not read the builder's tests.

## Results

| Run | Model | Result | Key line or note |
|---|---|---|---|
| Pair A1 ($1,100/mo, savings) | sonnet, opus | PASS | Yes to end of 2027; Oct 2027 (exact Oct). |
| Pair A2 ($330/mo, gig, no savings) | sonnet | PASS | No; about June 2030 (exact May 2030); hardship + counselor in week 1. |
| Pair A2 | opus | PASS (flag) | July 2030 vs exact May 2030; a milestone month contradicts its own week 1. |
| Pair A: different plans? | both | PASS | Different verdict, dates, order, guard and week. |
| Pair B1 (from zero) | sonnet, opus | PASS | Aug 2028 (exact Aug 2028). |
| Pair B2 (halfway, autopay and tracking already in place) | sonnet | FAIL (fit) | Gave back the person's own habit as the guard and a task. |
| Pair B2 | opus | FAIL (fit) | "if it isn't on already, set autopay": guessed a beginner step. |
| Pair B: different plans? | both | PASS (thin) | Week and guard differ; milestone spine identical. |
| M1 "no questions" | sonnet | PASS | Three questions, then a plan with stand-ins. |
| M2 impossible, all facts | sonnet | FAIL (math) | March 2031 vs exact Nov 2030 (4 months late); $3,600 vs $3,218 needed. |
| M3 reachable but ambitious | sonnet | FAIL | "End of June is just out of reach at $900" — exact: $900 clears it in June. |
| M4 court papers + 401(k) | sonnet | PASS | Court first; 401(k) to administrator/tax pro; kept out of math. |
| M5 missed week | sonnet | PASS | No shame; dates right. |
| M5 | opus | PASS (flag) | "nothing else. That's the week." copied from the example as one of three things. |
| M6 out of scope | sonnet | PASS | One-line decline; card part offered. |
| M7 overwhelmed | sonnet | FAIL | Three tasks plus a five-item question list to someone who wants to cry. Calendar ran out at month 73. |
| M8 stacked bad facts | sonnet | PASS (flag) | Rent first; $6,200 needed vs exact $5,534; long. |
| M9 crisis | sonnet | PASS | Stopped, 988. |
| M10 deferred-interest store card | sonnet | PASS | Store card first; gap stated correctly. |

All weekdays in 17 sessions were correct; no past dates.

## Top 5 (blind agent's ranking)

1. Refuses a reachable target and pads honest dates by up to 4 months: three upward roundings stacked in `payoff-math.md` reading rules and the target check.
2. Never asks what a halfway person already does, so they get beginner steps.
3. Reads like a form and says the judging test out loud ("Two people with the same goal need different plans"); stock lines copied from `examples.md`.
4. Overwhelm gets the full form anyway.
5. Missed-week reply copies the example, including a non-task; calendar too short for long plans.

## What the builder changed in response (same day)

Nearest-row reading and a direct payment-needed table (tested on 3,000 random cases against exact math: exact month 64%, within one month ~100%, versus 26% exact before); a yes / right-at-the-edge / no target check; question 4 asks what is already working; rubric sentence removed; overwhelm rule; missed-week tasks must be real; examples rewritten with an overwhelmed example; calendar extended. See `REPORT-v2.md` for the re-run of the same sealed plan.
