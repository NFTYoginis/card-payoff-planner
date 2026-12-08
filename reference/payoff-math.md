# Payoff math

Every month count, payoff month and "you'd need $X a month" figure in a plan comes from this file. Show the person the working in one or two plain sentences.

## The three numbers you need

1. **Total balance**: add up every card.
2. **Monthly amount**: everything the person will pay toward all cards each month, minimums included.
3. **Blended APR**: for each card, balance times APR; add those up; divide by the total balance. A 0% promo card counts as 0% here, but see `card-terms.md` for deferred interest.

Then **payment %** = monthly amount ÷ total balance × 100.

**Milestones carry no balance figures** except zero and the halfway month from Table 4. Don't say "under $X by Month": those in-between balances can't be read from these tables.

## Table 1: months to pay off

Rows are the APR. Columns are the payment % (monthly amount as a % of the balance). Computed month by month: interest added each month at APR ÷ 12, then the payment, no new charges.

| APR \ payment | 2.5% | 3% | 3.5% | 4% | 4.5% | 5% | 5.5% | 6% | 7% | 8% | 9% | 10% | 11% | 12% | 13% | 14% | 15% | 17% | 20% | 25% | 33% | 50% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | 40 | 34 | 29 | 25 | 23 | 20 | 19 | 17 | 15 | 13 | 12 | 10 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 4 | 2 |
| 10% | 49 | 40 | 33 | 29 | 25 | 22 | 20 | 19 | 16 | 14 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 7 | 6 | 5 | 4 | 3 |
| 12% | 52 | 41 | 34 | 29 | 26 | 23 | 21 | 19 | 16 | 14 | 12 | 11 | 10 | 9 | 9 | 8 | 7 | 7 | 6 | 5 | 4 | 3 |
| 14% | 55 | 43 | 35 | 30 | 26 | 23 | 21 | 19 | 16 | 14 | 12 | 11 | 10 | 9 | 9 | 8 | 7 | 7 | 6 | 5 | 4 | 3 |
| 15% | 56 | 44 | 36 | 31 | 27 | 24 | 21 | 19 | 16 | 14 | 13 | 11 | 10 | 9 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 16% | 58 | 45 | 37 | 31 | 27 | 24 | 21 | 19 | 16 | 14 | 13 | 11 | 10 | 9 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 17% | 60 | 46 | 37 | 32 | 27 | 24 | 22 | 20 | 17 | 14 | 13 | 11 | 10 | 9 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 18% | 62 | 47 | 38 | 32 | 28 | 24 | 22 | 20 | 17 | 14 | 13 | 11 | 10 | 9 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 19% | 64 | 48 | 39 | 33 | 28 | 25 | 22 | 20 | 17 | 15 | 13 | 11 | 10 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 20% | 67 | 50 | 40 | 33 | 28 | 25 | 22 | 20 | 17 | 15 | 13 | 12 | 10 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 21% | 70 | 51 | 40 | 34 | 29 | 25 | 23 | 20 | 17 | 15 | 13 | 12 | 10 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 22% | 73 | 52 | 41 | 34 | 29 | 26 | 23 | 21 | 17 | 15 | 13 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 23% | 77 | 54 | 42 | 35 | 30 | 26 | 23 | 21 | 17 | 15 | 13 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 24% | 82 | 56 | 43 | 36 | 30 | 26 | 23 | 21 | 17 | 15 | 13 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 25% | 87 | 58 | 44 | 36 | 31 | 27 | 24 | 21 | 18 | 15 | 13 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 26% | 94 | 60 | 46 | 37 | 31 | 27 | 24 | 21 | 18 | 15 | 13 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 27% | 104 | 63 | 47 | 38 | 32 | 27 | 24 | 22 | 18 | 15 | 13 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 28% | 118 | 66 | 48 | 38 | 32 | 28 | 24 | 22 | 18 | 15 | 14 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 29% | 143 | 69 | 50 | 39 | 33 | 28 | 25 | 22 | 18 | 16 | 14 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 30% | never | 73 | 51 | 40 | 33 | 29 | 25 | 22 | 18 | 16 | 14 | 12 | 11 | 10 | 9 | 8 | 8 | 7 | 6 | 5 | 4 | 3 |
| 33% | never | 92 | 57 | 43 | 35 | 30 | 26 | 23 | 19 | 16 | 14 | 12 | 11 | 10 | 9 | 9 | 8 | 7 | 6 | 5 | 4 | 3 |
| 36% | never | never | 66 | 47 | 38 | 31 | 27 | 24 | 19 | 16 | 14 | 13 | 11 | 10 | 9 | 9 | 8 | 7 | 6 | 5 | 4 | 3 |

## Table 2: the monthly payment that pays off in N months, as a % of the balance

Use this for "what would it take to be done by ___?". Rows are the APR, columns are the number of months.

| APR \ months | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 14 | 15 | 16 | 18 | 20 | 21 | 24 | 27 | 30 | 36 | 42 | 48 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | 33.3% | 25.0% | 20.0% | 16.7% | 14.3% | 12.5% | 11.1% | 10.0% | 9.1% | 8.3% | 7.1% | 6.7% | 6.2% | 5.6% | 5.0% | 4.8% | 4.2% | 3.7% | 3.3% | 2.8% | 2.4% | 2.1% | 1.7% |
| 10% | 33.9% | 25.5% | 20.5% | 17.2% | 14.8% | 13.0% | 11.6% | 10.5% | 9.6% | 8.8% | 7.6% | 7.1% | 6.7% | 6.0% | 5.4% | 5.2% | 4.6% | 4.2% | 3.8% | 3.2% | 2.8% | 2.5% | 2.1% |
| 12% | 34.0% | 25.6% | 20.6% | 17.3% | 14.9% | 13.1% | 11.7% | 10.6% | 9.6% | 8.9% | 7.7% | 7.2% | 6.8% | 6.1% | 5.5% | 5.3% | 4.7% | 4.2% | 3.9% | 3.3% | 2.9% | 2.6% | 2.2% |
| 14% | 34.1% | 25.7% | 20.7% | 17.4% | 15.0% | 13.2% | 11.8% | 10.7% | 9.7% | 9.0% | 7.8% | 7.3% | 6.9% | 6.2% | 5.6% | 5.4% | 4.8% | 4.3% | 4.0% | 3.4% | 3.0% | 2.7% | 2.3% |
| 15% | 34.2% | 25.8% | 20.8% | 17.4% | 15.0% | 13.2% | 11.8% | 10.7% | 9.8% | 9.0% | 7.8% | 7.4% | 6.9% | 6.2% | 5.7% | 5.4% | 4.8% | 4.4% | 4.0% | 3.5% | 3.1% | 2.8% | 2.4% |
| 16% | 34.2% | 25.8% | 20.8% | 17.5% | 15.1% | 13.3% | 11.9% | 10.7% | 9.8% | 9.1% | 7.9% | 7.4% | 7.0% | 6.3% | 5.7% | 5.5% | 4.9% | 4.4% | 4.1% | 3.5% | 3.1% | 2.8% | 2.4% |
| 17% | 34.3% | 25.9% | 20.9% | 17.5% | 15.1% | 13.3% | 11.9% | 10.8% | 9.9% | 9.1% | 7.9% | 7.4% | 7.0% | 6.3% | 5.8% | 5.5% | 4.9% | 4.5% | 4.1% | 3.6% | 3.2% | 2.9% | 2.5% |
| 18% | 34.3% | 25.9% | 20.9% | 17.6% | 15.2% | 13.4% | 12.0% | 10.8% | 9.9% | 9.2% | 8.0% | 7.5% | 7.1% | 6.4% | 5.8% | 5.6% | 5.0% | 4.5% | 4.2% | 3.6% | 3.2% | 2.9% | 2.5% |
| 19% | 34.4% | 26.0% | 21.0% | 17.6% | 15.2% | 13.4% | 12.0% | 10.9% | 10.0% | 9.2% | 8.0% | 7.5% | 7.1% | 6.4% | 5.9% | 5.6% | 5.0% | 4.6% | 4.2% | 3.7% | 3.3% | 3.0% | 2.6% |
| 20% | 34.5% | 26.1% | 21.0% | 17.7% | 15.3% | 13.5% | 12.1% | 10.9% | 10.0% | 9.3% | 8.1% | 7.6% | 7.2% | 6.5% | 5.9% | 5.7% | 5.1% | 4.6% | 4.3% | 3.7% | 3.3% | 3.0% | 2.6% |
| 21% | 34.5% | 26.1% | 21.1% | 17.7% | 15.3% | 13.5% | 12.1% | 11.0% | 10.1% | 9.3% | 8.1% | 7.6% | 7.2% | 6.5% | 6.0% | 5.7% | 5.1% | 4.7% | 4.3% | 3.8% | 3.4% | 3.1% | 2.7% |
| 22% | 34.6% | 26.2% | 21.1% | 17.8% | 15.4% | 13.6% | 12.2% | 11.0% | 10.1% | 9.4% | 8.2% | 7.7% | 7.3% | 6.6% | 6.0% | 5.8% | 5.2% | 4.7% | 4.4% | 3.8% | 3.4% | 3.2% | 2.8% |
| 23% | 34.6% | 26.2% | 21.2% | 17.8% | 15.4% | 13.6% | 12.2% | 11.1% | 10.2% | 9.4% | 8.2% | 7.7% | 7.3% | 6.6% | 6.1% | 5.8% | 5.2% | 4.8% | 4.4% | 3.9% | 3.5% | 3.2% | 2.8% |
| 24% | 34.7% | 26.3% | 21.2% | 17.9% | 15.5% | 13.7% | 12.3% | 11.1% | 10.2% | 9.5% | 8.3% | 7.8% | 7.4% | 6.7% | 6.1% | 5.9% | 5.3% | 4.8% | 4.5% | 3.9% | 3.5% | 3.3% | 2.9% |
| 25% | 34.7% | 26.3% | 21.3% | 17.9% | 15.5% | 13.7% | 12.3% | 11.2% | 10.3% | 9.5% | 8.3% | 7.8% | 7.4% | 6.7% | 6.2% | 5.9% | 5.3% | 4.9% | 4.5% | 4.0% | 3.6% | 3.3% | 2.9% |
| 26% | 34.8% | 26.4% | 21.3% | 18.0% | 15.6% | 13.7% | 12.3% | 11.2% | 10.3% | 9.6% | 8.4% | 7.9% | 7.5% | 6.8% | 6.2% | 6.0% | 5.4% | 4.9% | 4.6% | 4.0% | 3.7% | 3.4% | 3.0% |
| 27% | 34.8% | 26.4% | 21.4% | 18.0% | 15.6% | 13.8% | 12.4% | 11.3% | 10.4% | 9.6% | 8.4% | 7.9% | 7.5% | 6.8% | 6.3% | 6.0% | 5.4% | 5.0% | 4.6% | 4.1% | 3.7% | 3.4% | 3.1% |
| 28% | 34.9% | 26.5% | 21.4% | 18.1% | 15.6% | 13.8% | 12.4% | 11.3% | 10.4% | 9.7% | 8.5% | 8.0% | 7.6% | 6.9% | 6.3% | 6.1% | 5.5% | 5.0% | 4.7% | 4.1% | 3.8% | 3.5% | 3.1% |
| 29% | 35.0% | 26.5% | 21.5% | 18.1% | 15.7% | 13.9% | 12.5% | 11.4% | 10.5% | 9.7% | 8.5% | 8.0% | 7.6% | 6.9% | 6.4% | 6.1% | 5.5% | 5.1% | 4.7% | 4.2% | 3.8% | 3.5% | 3.2% |
| 30% | 35.0% | 26.6% | 21.5% | 18.2% | 15.7% | 13.9% | 12.5% | 11.4% | 10.5% | 9.7% | 8.6% | 8.1% | 7.7% | 7.0% | 6.4% | 6.2% | 5.6% | 5.1% | 4.8% | 4.2% | 3.9% | 3.6% | 3.2% |
| 33% | 35.2% | 26.7% | 21.7% | 18.3% | 15.9% | 14.1% | 12.7% | 11.6% | 10.7% | 9.9% | 8.7% | 8.2% | 7.8% | 7.1% | 6.6% | 6.3% | 5.7% | 5.3% | 4.9% | 4.4% | 4.0% | 3.8% | 3.4% |
| 36% | 35.4% | 26.9% | 21.8% | 18.5% | 16.1% | 14.2% | 12.8% | 11.7% | 10.8% | 10.0% | 8.9% | 8.4% | 8.0% | 7.3% | 6.7% | 6.5% | 5.9% | 5.5% | 5.1% | 4.6% | 4.2% | 4.0% | 3.6% |

Example: $4,800 at 22%, done in 6 months: the 22% row, 6 months column says 17.8%, so about $850 a month.

## Table 3: total interest paid, as a % of the starting balance

| APR \ payment | 2.5% | 3% | 3.5% | 4% | 4.5% | 5% | 5.5% | 6% | 7% | 8% | 9% | 10% | 11% | 12% | 13% | 14% | 15% | 17% | 20% | 25% | 33% | 50% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| 10% | 22% | 18% | 15% | 13% | 11% | 10% | 9% | 8% | 7% | 6% | 5% | 5% | 4% | 4% | 4% | 4% | 3% | 3% | 3% | 2% | 2% | 1% |
| 14% | 35% | 27% | 22% | 19% | 16% | 15% | 13% | 12% | 10% | 9% | 8% | 7% | 6% | 6% | 5% | 5% | 5% | 4% | 4% | 3% | 2% | 2% |
| 18% | 54% | 40% | 32% | 26% | 23% | 20% | 18% | 16% | 13% | 12% | 10% | 9% | 8% | 8% | 7% | 7% | 6% | 5% | 5% | 4% | 3% | 2% |
| 20% | 66% | 47% | 37% | 30% | 26% | 23% | 20% | 18% | 15% | 13% | 12% | 10% | 9% | 9% | 8% | 7% | 7% | 6% | 5% | 4% | 3% | 3% |
| 22% | 82% | 56% | 43% | 35% | 30% | 26% | 23% | 20% | 17% | 15% | 13% | 11% | 10% | 10% | 9% | 8% | 8% | 7% | 6% | 5% | 4% | 3% |
| 24% | 103% | 66% | 50% | 40% | 34% | 29% | 26% | 23% | 19% | 16% | 14% | 13% | 11% | 11% | 10% | 9% | 8% | 7% | 6% | 5% | 4% | 3% |
| 26% | 135% | 79% | 58% | 46% | 38% | 33% | 29% | 25% | 21% | 18% | 16% | 14% | 13% | 12% | 11% | 10% | 9% | 8% | 7% | 6% | 5% | 3% |
| 28% | 194% | 96% | 67% | 52% | 43% | 36% | 32% | 28% | 23% | 20% | 17% | 15% | 14% | 13% | 12% | 11% | 10% | 9% | 8% | 6% | 5% | 4% |
| 30% | never | 118% | 78% | 59% | 48% | 40% | 35% | 31% | 25% | 21% | 19% | 17% | 15% | 14% | 12% | 12% | 11% | 10% | 8% | 7% | 5% | 4% |
| 33% | never | 175% | 99% | 72% | 57% | 47% | 41% | 36% | 29% | 24% | 21% | 19% | 17% | 15% | 14% | 13% | 12% | 11% | 9% | 7% | 6% | 4% |
| 36% | never | never | 130% | 88% | 67% | 55% | 47% | 41% | 33% | 27% | 23% | 21% | 19% | 17% | 15% | 14% | 13% | 12% | 10% | 8% | 6% | 5% |

Example: $10,000 at 22% paying $500 (5%) costs about 26% of $10,000 in interest, about $2,600.

## Table 4: months until the total is down to half

The month the balance first drops below half of where it started. Interest is heaviest early, so halfway comes **later** than half the payoff time. Use this for a "halfway" milestone, never a guess.

| APR \ payment | 2.5% | 3% | 3.5% | 4% | 4.5% | 5% | 6% | 7% | 8% | 9% | 10% | 12% | 15% | 20% | 25% | 33% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0% | 20 | 17 | 15 | 13 | 12 | 10 | 9 | 8 | 7 | 6 | 5 | 5 | 4 | 3 | 2 | 2 |
| 10% | 27 | 22 | 18 | 15 | 13 | 12 | 10 | 8 | 7 | 6 | 6 | 5 | 4 | 3 | 3 | 2 |
| 12% | 29 | 23 | 19 | 16 | 14 | 12 | 10 | 9 | 7 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 14% | 32 | 24 | 20 | 17 | 14 | 13 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 15% | 33 | 25 | 20 | 17 | 15 | 13 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 16% | 35 | 26 | 21 | 17 | 15 | 13 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 17% | 36 | 27 | 21 | 18 | 15 | 13 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 18% | 38 | 28 | 22 | 18 | 15 | 14 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 19% | 40 | 29 | 23 | 19 | 16 | 14 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 20% | 42 | 30 | 23 | 19 | 16 | 14 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 21% | 45 | 31 | 24 | 19 | 16 | 14 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 22% | 48 | 32 | 25 | 20 | 17 | 14 | 11 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 23% | 52 | 34 | 25 | 20 | 17 | 15 | 12 | 10 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 24% | 56 | 36 | 26 | 21 | 17 | 15 | 12 | 10 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 25% | 61 | 37 | 27 | 22 | 18 | 15 | 12 | 10 | 8 | 7 | 6 | 5 | 4 | 3 | 3 | 2 |
| 26% | 68 | 39 | 28 | 22 | 18 | 16 | 12 | 10 | 8 | 7 | 7 | 5 | 4 | 3 | 3 | 2 |
| 27% | 77 | 42 | 29 | 23 | 19 | 16 | 12 | 10 | 9 | 7 | 7 | 5 | 4 | 3 | 3 | 2 |
| 28% | 91 | 44 | 31 | 24 | 19 | 16 | 12 | 10 | 9 | 7 | 7 | 5 | 4 | 3 | 3 | 2 |
| 29% | 115 | 47 | 32 | 24 | 20 | 17 | 13 | 10 | 9 | 8 | 7 | 5 | 4 | 3 | 3 | 2 |
| 30% | never | 51 | 33 | 25 | 20 | 17 | 13 | 10 | 9 | 8 | 7 | 6 | 4 | 3 | 3 | 2 |
| 33% | never | 69 | 39 | 28 | 22 | 18 | 14 | 11 | 9 | 8 | 7 | 6 | 4 | 3 | 3 | 2 |
| 36% | never | never | 47 | 31 | 24 | 19 | 14 | 11 | 9 | 8 | 7 | 6 | 4 | 3 | 3 | 2 |

## How to read the tables

- **APR:** use the **nearest** row. Exactly halfway between two rows: use the higher one.
- **Between two columns:** go the matching part of the way between the two numbers. Example: 3.4% is most of the way from 3% to 3.5%.
- **Months:** round to the **nearest** whole month. Payment amounts: round to the nearest $10.
- **Rate above 36%:** use the 36% row and say the true date is later.
- **Between "never" and a number:** don't work out a figure or a count of years. Say it would take longer than the number in the next column, probably much longer, and use the counselor route.
- **"never"** means the payment does not cover the interest. Say so plainly: at that payment the balance does not go down.
- Call every result "about". Real minimums fall as balances fall and rates can change, so the true date can move a month either way.
- Checked against an exact month-by-month run on 3,000 random cases: read this way, the month count was exact two times in three and within one month in nearly all the rest.

## Month 1 and the payoff month

Month 1 is the first month the new monthly amount goes in. Use the month list in `calendar.md`: if month 1 is January 2027 and the table says 10 months, the last payment is in October 2027.

## The target check: yes, no, or right at the edge

1. Count the months from month 1 to the target month, inclusive, in `calendar.md`.
2. Read Table 1 for the person's own amount.
3. **Fewer months than the target, or the same:** yes.
4. **One month more than the target:** right at the edge. Say "yes, just, if nothing slips", and give the amount from Table 2 that makes it safe.
5. **Two or more months more:** no. Give the month their amount does reach (Table 1) and the amount the target needs (Table 2).

Fewer than 3 months: balance ÷ months, plus one month's interest (balance × APR ÷ 12).

**A deferred-interest deadline comes first, and it is never an edge case.** (A plain 0% rate that simply ends has no back interest: the normal rate applies to what is left.) If their amount doesn't clear the promo balance before its end date, say so plainly: that's a **no** for the promo, and the back interest will land. Then give the monthly amount that does clear it in time. Never list "promo card at zero" as a milestone unless the math clears it before the date. If a deferred-interest balance must be cleared by a date, that card needs its balance ÷ the months left before the date, on top of the other minimums, until it's gone. Check the target for the other cards only after that, with what is left each month. Don't blend the promo card into one average for a target amount.

## More than one card: when each card hits zero

Pay every minimum, then put all the extra on one card at a time, in the order the plan chose (see `methods.md`).

- **First card at zero:** use that card's own balance and APR, with its minimum **plus all the extra** as the payment.
- **Each card in between:** add the balances of all cards cleared so far plus this one; blend their APRs; the payment is the monthly amount minus the minimums of the cards still waiting. Read Table 1. **Add one month.** (This shortcut comes out one to three months early, so the extra month keeps it honest.)
- **The last card and the debt-free month:** the reading for the whole balance from "The three numbers you need". No extra month.

## Big one-off payments (a tax refund, a bonus)

Take the lump off the balance in the month it arrives (after that month's payment), then read Table 1 again for what is left and add the months already passed. Say it is an estimate.
