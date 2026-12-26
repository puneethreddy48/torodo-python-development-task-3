# Task 3: Payment Run with Exact Decimals

This project calculates payments for tea growers based on the quantity of tea leaves supplied.

The program reads delivery records from a CSV file using Python's CSV module.

It groups the records using grower codes and calculates the total kilograms supplied by each grower.

A fixed rate of ₹24.50 per kilogram is used to calculate payments.

Python's Decimal module is used instead of float to avoid floating-point precision errors in financial calculations.

ROUND_HALF_UP is used to round payment amounts to two decimal places.

The program generates a payment_list.csv file containing each grower's total kilograms and payment amount.

Three test cases are included to verify the payment calculations.