# Devamalai ten-day green leaf payment rules (fictional)

Approved by the board of Devamalai Small Tea Growers' Co-operative (fictional). This is the only source of truth for the payment run. When the starter code and this document disagree, this document wins.

## 1. Money

- All money is in rupees with 2 decimal places (paise).
- Use Python's `decimal.Decimal` for every money and leaf value (kilograms, FLC, moisture). **Never use `float`** for money, not even for a moment.
- "Round to paise" means `ROUND_HALF_UP` to 2 decimal places: `1.005` becomes `1.01`, `0.125` becomes `0.13`, `2.675` becomes `2.68`.
- "Round to rupee" means `ROUND_HALF_UP` to 0 decimal places: `12.50` becomes `13`, `12.49` becomes `12`.

## 2. Payment cycles

- Growers are paid every ten days. A month has three cycles:
  - `C1` = days 1 to 10
  - `C2` = days 11 to 20
  - `C3` = day 21 to the last day of the month (8, 9, 10 or 11 days)
- A cycle ID looks like `2026-11-C2`.
- Every input file may contain rows from outside the cycle. Use only rows whose date falls inside the cycle, both end dates included.
- A cycle has two weighment rounds (shifts) per day: morning `M` and evening `E`. So `2026-11-C2` has 20 shifts and `2026-12-C3` has 22.

## 3. Value of each bag of leaf

For each collection row in the cycle:

1. Pick the rate chart for the leaf type: `rate_chart_clonal.csv` or `rate_chart_seedling.csv`. Rows are FLC (fine leaf count) in whole percent, columns are surface moisture in steps of 0.5 %, cells are rupees per kg. FLC and moisture in the data have one decimal place.
2. **Below standard:** if the FLC is lower than the chart's lowest row, **or** the moisture is higher than the chart's highest column (wet leaf), the bag is below standard. It is paid a flat rate: **₹12.00 per kg for clonal leaf, ₹10.00 per kg for seedling leaf**.
3. **Row:** otherwise, round the FLC **down** to a whole number (`71.9` uses row `71`). If that is higher than the chart's highest row, use the highest row.
4. **Column:** round the moisture **up** to the next multiple of 0.5 (`2.1` uses column `2.5`, `2.5` stays `2.5`, `0.0` stays `0.0`).
5. Amount of the bag = kg × rate, **rounded to paise**.

## 4. Leaf value and bonus

- **Leaf value** = the sum of all bag amounts in the cycle.
- **Shifts supplied** = the number of different (date, shift) pairs in which the grower brought leaf at least once. Two bags in the same shift (clonal and seedling) count as one shift.
- **Bonus threshold** = 80% of the cycle's shifts, rounded **up** to a whole number. For a 20-shift cycle that is 16. For 22 shifts it is 18. For 16 shifts it is 13.
- **Regular supplier bonus:** if shifts supplied ≥ bonus threshold, the bonus is ₹0.50 × total kg in the cycle (clonal and seedling, below-standard kg included), rounded to paise. Otherwise the bonus is 0.00.
- **Gross** = leaf value + bonus.

## 5. Deductions

Work out what is **due** for each item below, in this exact order:

| Order | Kind (`kind`) | Due |
| --- | --- | --- |
| a | `carry_forward` | The amount in `opening_carry_forward.csv` for this grower (0 if none). |
| b | `share_capital` | Only for growers who joined **fewer than 365 days** before the last day of the cycle (`(cycle_end - joined_on).days < 365`). 2% of the **leaf value** (not the bonus), rounded to paise, **capped at ₹150.00**. |
| c | `loan` | For each of the grower's loans in `loan_ledger.csv`, sorted by `loan_id`: the smaller of `instalment` and `balance_before_cycle`. A loan with balance 0 has nothing due. |
| d | `inputs` | The total of the grower's `input_sales.csv` amounts (fertiliser and other inputs bought on credit) dated inside the cycle. |

Then recover them **one by one in that order** from the gross:

- Start with `remaining = gross`.
- For each item: `recovered = min(due, remaining)`, then `remaining = remaining - recovered`.
- Net pay can never be negative.

What happens to the part that was **not** recovered:

- Unrecovered `carry_forward`, `share_capital` and `inputs` amounts are added together. That total is the grower's **closing carry-forward** for the next cycle.
- An unrecovered loan instalment is **not** carried forward. The loan balance simply goes down only by what was recovered: `balance_after = balance_before_cycle - recovered`.

## 6. Net and amount paid

- **Net** = gross − total recovered.
- **Amount paid** = net rounded to rupee.
- **Rounding** = amount paid − net. It can be negative (for example −0.17) or positive (up to +0.50).

## 7. How the grower is paid

Clean the bank details first: remove spaces and hyphens from `account_no`; strip spaces from `ifsc` and change it to upper case. Then:

- A valid account number has **9 to 16 digits** and nothing else.
- A valid IFSC is 11 characters: 4 letters, then the digit zero, then 6 letters or digits (`^[A-Z]{4}0[A-Z0-9]{6}$`).

| Situation | Payment mode | Exception row |
| --- | --- | --- |
| Amount paid is 0 | `none` | `nothing_to_pay` |
| `payment_mode` is `bank` and both details are valid | `bank` | none |
| `payment_mode` is `bank` but a detail is invalid | `cash` | `invalid_bank_details` |
| `payment_mode` is `cash` | `cash` | none |

For `invalid_bank_details`, the detail column is `account_no`, `ifsc` or `account_no;ifsc` (whichever failed). For `nothing_to_pay` the detail is empty. The statement shows the last 4 digits of the cleaned account number for bank payments.

Also write one `below_standard_leaf` exception for every grower who had any below-standard kg. The detail is the kg with 2 decimals, for example `3.20`.

## 8. Who gets a statement

Every grower who has **at least one** of these: a collection row inside the cycle, an opening carry-forward above 0, a loan with `balance_before_cycle` above 0, or an input sale inside the cycle.

## 9. Outputs of a payment run

All files go to `out/<cycle-id>/`, for example `out/2026-11-C2/`.

| File | Content |
| --- | --- |
| `statements/<grower_code>.txt` | One statement per grower, made with `render_statement()` from the starter. Do not change its layout. |
| `bank_credit_<cycle-id>.txt` | The bank upload file. See `BANK-FILE-FORMAT.md`. |
| `cash_register.csv` | `centre_id,grower_code,display_name,amount` for every cash payment. Sorted by centre, then grower code. |
| `carry_forward_closing.csv` | `grower_code,amount` for every grower whose closing carry-forward is above 0. Sorted by grower code. |
| `loans_closing.csv` | `loan_id,grower_code,balance_before,recovered,balance_after` for **every** loan in `loan_ledger.csv`. Sorted by loan ID. |
| `exceptions.csv` | `grower_code,reason,detail`. Sorted by grower code, then reason. |
| `summary.json` | Totals for the run. Keys are listed in the README. Money values are strings with 2 decimals, for example `"152340.75"`. |

All money in CSV files is written with exactly 2 decimals.
