# Pandas as a query engine: query/isin/between, NamedAgg, window ops, merge safety, pivot_table

## Requirements

Five parts drilling pandas-as-a-query-engine tools this repo hadn't covered yet: `.query()` /
`.isin()` / `.between()`, named aggregation, time-series window ops, merge safety (`validate=`,
`indicator=True`), and `pivot_table` with margins. Each part names the tool it's testing but not
how to apply it — `work.ipynb` states the desired outcome for each part.

Dataset (all in `data/`):
- `daily_sales.csv`: `date`, `store_id`, `revenue` — 3 stores × 90 days (2023-01-01 to
  2023-03-31), 270 rows.
- `customers.csv`: `customer_id`, `customer_name` — 15 real customers, **plus one deliberate
  duplicate row**: `customer_id` 7 appears twice, once as `"Customer 7"` and once as
  `"Customer 7 (duplicate)"` — a data-quality bug baked in on purpose.
- `orders.csv`: `order_id`, `customer_id`, `order_amount` — 40 orders. 3 of them
  (`order_id` 27, 30, 40) reference a `customer_id` that doesn't exist in `customers.csv` at
  all — another deliberate data-quality issue.

### a. `.query()` / `.isin()` / `.between()`

Using a single `.query()` call, filter `daily_sales` to rows where `store_id` is one of
`[1, 3]` — via `.isin()` — **and** `revenue` is between 2000 and 3200 inclusive — via
`.between()`. Save as `part_a.csv`: `date`, `store_id`, `revenue` — 129 rows.

### b. Named aggregation

Using named aggregation in a single `.groupby("store_id").agg(...)` call, compute per store:
`total_revenue` (sum), `avg_revenue` (mean, rounded to 2 decimal places), `n_days` (count),
`max_revenue` (max). Save as `part_b.csv`: `store_id`, `total_revenue`, `avg_revenue`, `n_days`,
`max_revenue` — 3 rows.

### c. Time-series window ops

For `store_id == 1` only, sorted by `date` ascending, add five columns describing `revenue`
over time: `rolling_7d_avg_revenue` — a 7-day rolling average, rounded to 2 decimals;
`revenue_prev_day` — the previous day's revenue; `revenue_diff` — the day-over-day change;
`cumulative_revenue` — the running total from the start of the period; `revenue_pct_change` —
the day-over-day percent change, rounded to 2 decimals. Rows without enough prior history for a
given column should be null there. Save as `part_c.csv`: `date`, `store_id`, `revenue`,
`rolling_7d_avg_revenue`, `revenue_prev_day`, `revenue_diff`, `cumulative_revenue`,
`revenue_pct_change` — 90 rows.

### d. Merge safety: `validate=` and `indicator=True`

Merge `orders` against `customers` in a way that (1) enforces the cardinality you actually
expect on the "one" side of the relationship via `validate=`, and (2) uses `indicator=True` to
tell apart orders that found a matching customer from ones that didn't. The merge should account
for all 40 orders. Save as `part_d.csv`: `order_id`, `customer_id`, `customer_name` (null where
there's no matching customer), `match_status` — `"matched"` or `"orphaned_customer_id"`. Sorted
by `order_id`.

### e. `pivot_table` with margins

Using `pivot_table` with margins, build a table from `daily_sales` with `store_id` as rows,
calendar month (`1`, `2`, `3` for Jan/Feb/Mar) as columns, and summed `revenue` as values,
including row and column totals labeled `"All"`. Save as `part_e.csv` with `store_id` cast to a
string (so the `"All"` row shares a dtype with the real store ids): columns `store_id`, `1`,
`2`, `3`, `All` — 4 rows (3 stores + the `All` totals row).

All five output files go in this task folder, next to `work.ipynb`.

## Notes

- (a) should read like a `WHERE` clause, not a chain of `df[...]` boolean masks.
- (b): compare what a plain dict-of-lists `.agg()` call would leave you with for column names
  versus named aggregation.
- (c)'s leading nulls (more of them for the rolling average than for the rest) are expected and
  correct — don't fill them in, they're a real signal that there isn't enough history yet.
- (d): look closely at both input files before deciding what "enforcing cardinality" requires
  here — something about one of them should make you stop and check.
- (e): think about why the `"All"` row forces a dtype decision on `store_id` that wouldn't come
  up otherwise.

Self-check everything at once:
```bash
python tools/check_task.py 019
```
Or just one part while you're working on it:
```bash
python tools/check_task.py 019 --part d
```
