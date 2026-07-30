# Find consecutive-day sales streaks above each store's annual average

## Requirements

You have one year of daily sales for a chain of stores. Find every period where a store's daily
sales stayed above **that store's own annual average** for **5 or more consecutive days**.

This is the classic "gaps and islands" SQL pattern: identify runs (islands) of consecutive rows
sharing a condition, separated by breaks (gaps).

The dataset is located in the `data/daily_sales.csv` file. Columns:

- `store_id` (type: int)
- `sale_date` (type: date, `YYYY-MM-DD`, one row per store per day, full year 2023)
- `sales` (type: float)

Using SQL (via DuckDB — see `work.ipynb` for how tables are registered):

**a.** For each store, compute its annual average `sales` across all 365 days.

**b.** For each `(store_id, sale_date)`, flag whether that day's `sales` is above that store's
annual average.

**c.** Group consecutive `True`-flagged days per store into runs, and keep only runs of length
**≥ 5**. (Standard technique: `ROW_NUMBER()` over all days minus `ROW_NUMBER()` over only the
flagged days, both ordered by date and partitioned by store, produces a constant value for each
consecutive run — group by that.)

**d.** Save the results as a CSV file named `streaks.csv` in this task folder, with exactly these
four columns, one row per qualifying streak:

| column | type | description |
|---|---|---|
| `store_id` | int | |
| `start_date` | date (`YYYY-MM-DD` string) | first day of the streak |
| `end_date` | date (`YYYY-MM-DD` string) | last day of the streak |
| `streak_length` | int | number of consecutive days in the streak (≥ 5) |

## Notes

- A store can have multiple, non-overlapping qualifying streaks across the year — include all of
  them, one row each.
- `(store_id, start_date)` uniquely identifies each row — a store can't start two streaks on the
  same day.
- Because the average is computed from noisy daily data, don't be surprised if most stores have
  *some* qualifying streaks even without an obvious "event" behind them — day-to-day sales
  naturally sit above or below their own yearly average about half the time, so 5-in-a-row runs
  aren't as rare as intuition suggests over a 365-day window. A few stores in this dataset also
  have a deliberate, more pronounced multi-day spike (e.g. a promotion) — those should show up as
  your longest streaks.
- Tests are row-order agnostic, but the column names and one-row-per-streak shape must match
  exactly.

Self-check with:
```bash
python tools/check_task.py 007
```
