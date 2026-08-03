# Feature engineering & imputation toolkit

## Requirements

Seven small parts, each drilling one feature-engineering or imputation concept that isn't
exercised elsewhere in this repo (the earlier cleaning tasks handle missing data with
group-wise, business-logic-driven fills — this task instead drills the generic, off-the-shelf
techniques you'd reach for when there's no such logic available). All parts use
`data/customers.csv`; each part reads it fresh and is independent of the others. `work.ipynb`
states the desired outcome for each part without naming the technique.

Dataset: `data/customers.csv` — `customer_id`, `signup_date`, `first_purchase_date`, `age`,
`annual_spend` (float, ~10% missing), `loyalty_tier` (`Bronze` / `Silver` / `Gold` / `Platinum`,
in that increasing order).

### a. Date features

From `signup_date`, derive four new columns: `signup_year`, `signup_month`,
`signup_dayofweek` (Monday = 0, ..., Sunday = 6), `signup_is_weekend` (`1` if Saturday or
Sunday, else `0`). Save as `part_a.csv`: `customer_id`, `signup_year`, `signup_month`,
`signup_dayofweek`, `signup_is_weekend`.

### b. Duration between two dates

Compute `days_to_first_purchase` = the number of days between `signup_date` and
`first_purchase_date`. Save as `part_b.csv`: `customer_id`, `days_to_first_purchase` (int).

### c. Binning a continuous variable

Bin `age` into `age_group` using these boundaries: `[18, 30)` → `"18-29"`, `[30, 45)` →
`"30-44"`, `[45, 60)` → `"45-59"`, `[60, 75)` → `"60-74"`. Save as `part_c.csv`: `customer_id`,
`age`, `age_group`.

### d. IQR-based outlier clipping

Using only customers with a non-missing `annual_spend` (drop the rest for this part), compute
the IQR bounds (`Q1 - 1.5*IQR` to `Q3 + 1.5*IQR`) on `annual_spend` and clip values to that
range. Save as `part_d.csv`: `customer_id`, `annual_spend_clipped` — one row per non-missing
customer (54 rows).

### e. Generic imputation

Fill every missing `annual_spend` with the **median** of the non-missing values in that same
column (no grouping this time — one number for the whole dataset). Save as `part_e.csv`:
`customer_id`, `annual_spend_imputed` — all 60 customers, no missing values remaining.

### f. Ordinal encoding

Encode `loyalty_tier` as `loyalty_tier_encoded`, using the order `Bronze` < `Silver` < `Gold` <
`Platinum` → `0, 1, 2, 3`. Save as `part_f.csv`: `customer_id`, `loyalty_tier`,
`loyalty_tier_encoded`.

### g. Min-max scaling

Starting from `annual_spend` with missing values filled the same way as part (e), scale it to
the `[0, 1]` range (rounded to 4 decimal places) using the column's own min and max. Save as
`part_g.csv`: `customer_id`, `annual_spend_scaled` — all 60 customers.

All seven output files go in this task folder, next to `work.ipynb`.

## Notes

- Row order isn't checked for any part.
- Part (d) and (e) both deal with `annual_spend`'s missing values, but solve different problems
  — don't drop rows in (e), and don't impute in (d). They're independent parts operating on the
  same raw column.
- Part (g) needs the same imputed values as part (e) as an intermediate step, but is graded on
  the final scaled column, not the imputation itself.

Self-check everything at once:
```bash
python tools/check_task.py 017
```
Or just one part:
```bash
python tools/check_task.py 017 --part d
```
