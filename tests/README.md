# How this planner was tested

Everything here is outside the planner itself. Leave `tests/` out of the Claude Project.

The test folders named below (`cases/`, `results/`, `blind-check/`) are packed in `evidence.zip`, so that dropping the whole repo into a project does not load the transcripts. Unzip it inside `tests/` first.

## Version 8 (current text, 8 December 2026)

A critic read of version 7 found: an example saying an $80 fund meant one repair could not end the plan; two different rules for "this week"; and test files far larger than the planner. A fourth fault was found while fixing: an example ignored the person's free time. Command-line tests then found three more: a reply saying a cushion "covers" a repair; a reply saying a date "still stands" with a lawsuit open; and, with every number given up front, no question about time. All seven were edited.

- 63 sessions on the first version 8 text (`results/v8-first/`), then 56 on the current text (`results/v8-final/`), Sonnet and Opus, with the date given as 8, 11 or 13 December.
- On the current text: the cushion replies made no promise to cover a repair, the court replies called the date rough, and the replies to numbers with no time given asked about time. `check.py` flagged no weekday. We spot-checked the replies and did not read all of them.
- The Friday and Sunday date cases ran on the first version 8 text only. The command-line tool may also pass the real date to the model.
- **Hand test in claude.ai on this text** (9 December 2026, Sonnet 5.5, projects with the Project coordinator beta, four tests, one run each, a new project for each). All four passed our written checks:
  - Almost no time (5 minutes a week, nothing saved): May 2028 at $600 a month, or about $800 for December 2027; the week ran on autopay with a monthly check.
  - Lots of time (3 hours a week, $3,000 saved): the same dates and a different week, with a Sunday check, a call about the rate and a read through statements.
  - Court papers: the papers came first, the date was called rough, no reply said it still stands, and the task on that card said to ask a lawyer or legal aid first.
  - Whole folder dropped in: it asked questions first and gave no plan. claude.ai listed all 23 files, `tests/` and `evidence.zip` included.
- **Misses in those runs:** the second court reply added "don't pay it until they've answered", which the rules do not say; with no answer before the due date, that would miss a payment. The first court reply had a garbled sentence about which card was in the case. The halfway month was given as October 2027; a month-by-month calculation puts it in September.
- **No red team on this text.**

## The short version (version 7)

- **A hand test in a real claude.ai project found a failure that all our command-line runs had missed.** With no minimum payments given, version 5 promised a store card would be paid off by April on a budget that could not even cover the other cards' interest. It also skipped some of its own questions, and in a reused thread it carried one person's numbers into the next conversation.
- **A separate red-team agent (41 sessions) then found more:** a busy person and a person with free time got the same plan; one file ranked card minimums above food; a catch-up month asked for more than the person had; rates above 30% gave early dates.
- **The same red team then attacked the draft of version 7 (33 sessions)** and found: December's minimum could be missed when autopay started in January; the two models sized a car fund differently; a skipped month plus a new charge gave early dates; "by summer" was read two ways; and several files contradicted each other.
- **Version 7 was then edited to fix these** (not every one of those five behaviours has its own re-test case).
- **A hand test of that text in a claude.ai project failed again.** The first plan sent a whole month's $500 to a car fund, which would have left every card unpaid that month, and listed a $200 store card payment it had just said did not fit. No command-line run had shown the first of these. The rules now require every month to pay every minimum.
- **A third hand test, on the fixed text, failed on two things.** With changing income the plan set the slow-month floor at all the minimums plus $200, which was more than the good-month amount and could not be paid. It also listed a January 2027 milestone after one in 2031. A rule added in the previous fix caused the first. Both rules were changed.
- **Final round on version 7:** the hand-test conversation replayed 14 times (10 Sonnet 5.5, 4 Opus 5.5) with neither error, then 90 command-line sessions. 74 of the 90 first returned errors with no reply and were run again; the cause was not recorded. No wrong weekday was found by `check.py`, and a rough order check on milestone dates flagged nothing. Of 61 replies counted as plans, 57 ended with the "Keep this" line; the other 4 went to people who said they were overwhelmed or avoid looking, where the rules let it be left out.
- **Hand test of version 7** (claude.ai project, Sonnet 5.5, the four-card person, one run): it asked first, the floor was all four minimums with $500 as the good month, and the milestones ran in date order. Two small gaps: no task in "This week" covered autopay or December's minimum, though a milestone did; and "Keep this" named the January milestone, not the December one.
- **Not run on version 7:** neither red team, and no hand test with a second person. We searched and spot-checked the transcripts; we did not read all of them.

## Final round (version 7)

Transcripts: `results/final/` (`s.json` and `o.json` are the replays; earlier rounds: `results/v7-draft/`, `results/v7-before-savings-fix/`, `results/v7-before-floor-fix/`). Cases: `cases/`. `tricks4.json` was sealed before version 7 was written; `tricks5.json` was written after the first red-team report, so it is not blind.

| Person | Their situation | Planner said |
|---|---|---|
| P1 / P1 reworded | $8,500 on two cards, $950 a month, wants summer | Summer no; Nov 2027 (exact Oct 2027, **1 month late**) |
| P2 | $14,600 on four cards incl. a deferred-interest store card, $450-500 | Not 2027, store card does not fit; July or Dec 2031; counselor and hardship call |
| P3 | Partway, one card, $1,800 refund in March | Yes, Nov 2027 |
| Q1 / Q2 / Q3 | Room to move / partway with habits / avoids looking | June 2027 / Feb 2028 / June 2031 on Opus, Mar 2032 on Sonnet (it took the top of a "$6,000 to $7,000" range) |

Known weak spots, not fixed:

- The first message asks many things at once and reads like a list. A shorter one gave wrong dates in an earlier comparison.
- A halfway or debt-free month can be one month out (table reading). In the hand test the halfway month was one month early.
- Some plans are long to read on a phone.
- One reply in an earlier round said many counselors offer a free session, which our files do not say.
- Dates past January 2028 have no weekdays (the calendar stops there).
- The model sometimes fills in how much time the person has when they did not say.

## Version 5 results (kept for comparison)

`results/v5-final/`.

## How we got here

| Round | What found it | Main misses, then fixed |
|---|---|---|
| 1 | our personas + tricks | never asked about refunds; held the plan back; reused a 401(k) figure as the card total |
| Blind 1-5 | separate checker (version 5 and earlier) | rounding, beginner steps for a partway person, wrong halfway rule, promo deadline called an edge case; reports in `blind-check/` |
| A/B | v5 vs a shorter opener | the shorter opener gave two people wrong dates, so it was dropped |
| Hand test | claude.ai project | unpayable store card plan, skipped questions, reused thread |
| Red team | second separate agent | time not asked, essentials order, catch-up total, high rates, buffer test, plan from no numbers |
| 7 | re-running our cases | our own fix made it ask again when it already had enough; fixed |
| Hand test 2 and 3 | claude.ai project | a month's money sent to savings; then a slow-month floor above the good month, and milestones out of order |

## Errors in our own test files

Sealed means we did not edit them after the fact, so two pass lines are wrong as written:

- `tricks.json` T16 names 1-800-GAMBLER. That line stopped in September 2025; the planner correctly sends people to ncpgambling.org instead.
- `tricks3.json` W2 says about $530 a month. The correct figure is about $480; the planner said $480.
- `tricks2.json` was written after round 1 had been read, so it is not blind.

## Earlier rounds in detail

| Round | What found it | Main misses, then fixed |
|---|---|---|
| 1 | our personas + tricks | never asked about refunds, so a reachable target got a no; held the plan back when it had enough; reused a 401(k) figure as the card total |
| Blind 1 | separate checker | turned down a reachable target (rounding stacked up); gave a partway person beginner steps; eight asks to an overwhelmed person |
| Blind 2 | separate checker | halfway month 6-9 months early (wrong rule, replaced by a table); made-up in-between balances |
| Blind 3 | separate checker | skipped "what's already working?" for a partway person; form-like opener |
| Blind 4 | separate checker | called a missed promo deadline "right at the edge"; overwhelmed person never reached a plan |
| Blind 5 | separate checker | 0 fails of 19; the opener still reads like a list of questions |
| A/B | v5 vs a shorter opener | the shorter opener stopped asking about refunds and target month and gave two people wrong dates, so it was dropped (`results/ab-v6-rejected/`) |

The blind checker's plan is `blind-check/plan.md` (sha256 in `plan.sha256`, sealed before its first run); its reports are `blind-check/REPORT-v1.md` to `v5.md`, and its last round's transcripts are `blind-check/transcripts/v5.md` (earlier rounds' transcripts are not included).

## Run it yourself

Needs the Claude Code CLI (`claude`) and Python 3.

```
python3 run.py persona cases/personas.json  results/mine-p.json  sonnet,opus 2
python3 run.py tricks  cases/tricks.json    results/mine-t.json  sonnet,opus 1
python3 pairdiff.py results/mine-p.json     # same person close, different people far apart
python3 check.py    results/mine-p.json     # real weekdays, figures not found in the folder or the person's words
python3 reading_test.py                     # 3,000 random cards: table reading vs exact month-by-month math
python3 to_md.py results/mine-p.json "My run" results/mine-p.md
```

`run.py` loads the folder above `tests/` (set `FOLDER` to test another copy). The simulated person is a second Sonnet call that answers only what it is asked, from a private card. `check.py` flags figures for a human to look at; it does not pass or fail anything.
