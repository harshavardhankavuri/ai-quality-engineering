# Week 02 notes

Hours spent: 3

Confidence (1 to 5): 4

## Test inputs (at least 8)

| # | Item | Quantity | Unit price | Discount % | Tax % | Expected total | Actual total | Pass? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | Widget | 2 | 10.00 | 10 | 20 | 21.60 | 21.60 | Yes |
| 2 | Book | 3 | 19.99 | 0 | 0 | 59.97 | 59.97 | Yes |
| 3 | Freebie | 1 | 100.00 | 100 | 20 | 0.00 | 0.00 | Yes |
| 4 | Bolt | 0 | 50.00 | 10 | 20 | 0.00 | 0.00 | Yes |
| 5 | Mug | 1 | 12.50 | 0 | 20 | 15.00 | 15.00 | Yes |
| 6 | Snacks | 4 | 2.75 | 5 | 5 | 10.97 | 10.97 | Yes |
| 7 | Laptop | 2 | 499.99 | 15 | 8 | 917.98 | 917.98 | Yes |
| 8 | Cable | 5 | 3.20 | 25 | 0 | 12.00 | 12.00 | Yes |

## Explain without notes

1. **Why does `input()` return a string, and what can go wrong if you forget?**
   Captures input as text to ensure type safty and consistency, requiring type convertion to other data types

2. **When would you choose `None` rather than `0` or `""`?**
None is used to represent the absence of value while '0' is a int value and "" is a blank string

3. **Why is `float` risky for money?**
   as float is a binary floating type and it can not excatly represent few decimal values 0.1, 0.2, 0.7

## Predictions I got wrong, and why

## Gaps to revisit

## Next step
