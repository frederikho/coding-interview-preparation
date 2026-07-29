# Clean a messy retail orders export

## Business framing

A regional retail chain's order-management system exports data inconsistently across store
locations. Finance wants a trustworthy `total_amount` per order before it goes into next
quarter's revenue dashboard — right now the raw export has typos, mixed formats, and a few
rows that look like data-entry errors.

## Dataset

`data/orders_raw.csv` (generate with `python data/generate_data.py`, seed=42), ~610 rows:

| column | raw type | issue(s) |
|---|---|---|
| `order_id` | int | a handful of exact duplicate rows exist |
| `customer_name` | str | clean |
| `region` | str | inconsistent casing/whitespace (`" North"`, `"Sth"`, `"west "`, ...), ~2% missing |
| `order_date` | str | three different date formats mixed together |
| `quantity` | int | clean |
| `unit_price` | str | currency-formatted (`"$12.50"`), ~4% missing |
| `discount_pct` | str | percent-formatted (`"10%"`) |
| `total_amount` | float | ~6% missing, **not at random** (correlates with order status), plus a handful of extreme outliers (~100x too large) |
| `status` | str | inconsistent casing (`"Completed"`, `"COMPLETED"`, `"completed"`) |

## Deliverables

Work in `work.ipynb`. Produce a function `clean_orders(path) -> pd.DataFrame` that returns a
dataframe `orders_clean` with:

1. `region` and `status` normalized to a single consistent casing/spelling per category (4
   regions, 3 statuses).
2. Exact duplicate rows removed.
3. `order_date` parsed into a proper `datetime64` column, regardless of the original format.
4. `unit_price` and `discount_pct` converted to numeric (`float`), stripped of `$`/`%`/`,`.
5. Missing `unit_price`: impute using the median unit price **within the same region** (not the
   global median).
6. Missing `total_amount`: recompute it from `quantity * unit_price * (1 - discount_pct/100)`
   rather than dropping or imputing blindly — explain in a markdown cell why this is possible
   here and wouldn't always be.
7. Outliers in `total_amount`: detect rows where the recomputed and raw `total_amount` disagree
   by more than 10x (a proxy for the injected data-entry errors), and correct them using the
   recomputed value. Report how many rows this affected.
8. A short markdown summary: how many rows were dropped/changed, and one sentence on which issue
   would most distort a naive `SUM(total_amount)` if left unfixed.

## Notes

- Don't drop rows just because `total_amount` was originally missing/wrong — recomputing is
  possible and better here since you have the inputs. In a real dataset without `quantity`/
  `unit_price`, dropping or flagging would be the right call instead — that's the judgment call
  worth stating explicitly.
- Region-wise imputation for `unit_price` is deliberate: prices genuinely differ by region in
  this dataset (regional pricing), so a global median would be a worse estimate.
