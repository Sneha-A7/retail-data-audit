# Cafe Sales Data Quality Audit

## Dataset
Source: Cafe Sales (Dirty Data for Cleaning Training) by ahmedmohamed2003, Kaggle.
Rows: 10,000 transactions from 2023. Columns: 8.

## Validation results
- No duplicate rows and no duplicate Transaction IDs.
- Total Spent equals Quantity × Price Per Unit in every row where all three values are valid (0 mismatches).
- Invalid values were stored as blanks, ERROR, or UNKNOWN. The SQL audit and the Excel Issues Log both confirm the same counts.

## Invalid values found (before cleaning)
| Column | Invalid values |
|---|---|
| Item | 969 |
| Quantity | 479 |
| Price Per Unit | 533 |
| Total Spent | 502 |
| Payment Method | 3,178 |
| Location | 3,961 |
| Transaction Date | 460 |

## Cleaning rules
- Price Per Unit was filled from a fixed price list, since each item has one price: Coffee 2.0, Tea 1.5, Sandwich 4.0, Salad 5.0, Cake 3.0, Cookie 1.0, Smoothie 4.0, Juice 3.0.
- Quantity was recovered as Total Spent ÷ Price Per Unit.
- Total Spent was recovered as Quantity × Price Per Unit.
- Recovery ran in that order: price first, then quantity, then total.
- Item was not recovered from price, because two items share each of the prices 3.0 and 4.0.
- Payment Method, Location, and Transaction Date have no recovery rule and were set to Unknown or left blank.

## Results after cleaning
| Column | Before | After | Reduction |
|---|---|---|---|
| Quantity | 479 | 23 | 95.2% |
| Price Per Unit | 533 | 54 | 89.9% |
| Total Spent | 502 | 23 | 95.4% |

Recovered: 479 prices, 456 quantities, 479 totals.

## Remaining limitations
- 969 transactions (9.7%) have no usable item name.
- 3,178 Payment Method and 3,961 Location values are missing with no way to recover them.
- 460 transaction dates are invalid.

## Recommendations
1. Use a fixed item menu with required item selection at point of sale.
2. Make Payment Method and Location required fields.
3. Validate dates on entry and reject placeholder values such as ERROR or UNKNOWN.
4. Calculate Total Spent automatically from Quantity and Price Per Unit.