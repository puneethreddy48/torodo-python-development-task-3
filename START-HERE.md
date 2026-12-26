# Start here: Task 3, Payment Run with Exact Decimals

This is all you need for your certificate. `README.md` describes the full project. It is optional, for those who want to do more.

## Steps

1. **See the problem.** In Python, print 0.1 + 0.2. The result is not exactly 0.3. This is why money needs the Decimal type.
2. **Open the deliveries.** Read starter/data/collections_2026-11-C2.csv with Python. Each row is one delivery: who, how many kilograms (kg) and which quality.
3. **Add up per grower.** Work out the kilograms of each grower_code. Use Decimal and not float.
4. **Work out the payment.** Use one price for all: 24.50 rupees for each kilogram. Round to two places with ROUND_HALF_UP.
5. **Test it.** Write three small tests with assert, for example: 10 kg must give 245.00. Try 0 kg too.
6. **Save a list.** Save a CSV file with grower, kilograms and payment, and print the total. In 5 to 8 sentences: how does it work, and why did you use Decimal?

## What you submit

- One public link to your GitHub repository or Colab notebook with the code, the tests and the list

Write this title at the top of your work: **Task 3: Payment Run with Exact Decimals**

Paste one link that opens without signing in into Task 3 on your Torodo dashboard. More links go into the note for your reviewer.

## What your reviewer looks for

- All amounts use Decimal and have two places.
- Three tests run without an error.
- The total of the list is printed.
