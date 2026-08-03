# Loading & reshaping: skiprows/encoding, melt, pivot_table, MultiIndex, explode, JSON

## Requirements

Six small parts, each drilling one loading/reshaping concept that isn't exercised elsewhere in
this repo. Different parts use different source files — read each part's file fresh in
`work.ipynb`; parts don't depend on each other. `work.ipynb` describes the *desired outcome* for
each part without naming the technique — figuring out which tool produces that outcome is the
point. This `task.md` is more explicit, if you want to check your approach after (or instead of)
puzzling it out.

### a. Load a file with junk preamble rows in a non-default encoding

`data/raw_survey_export.csv` has two lines of tool-generated preamble text before the real
header row, and is encoded as Latin-1 (`ISO-8859-1`), not UTF-8 — reading it with pandas'
defaults will raise a `UnicodeDecodeError`. Load it correctly. Save as `part_a.csv`: `region`,
`satisfaction_score`, `notes` (accented characters must render correctly, e.g. `"Résumé
pending"`, not mojibake or an error).

### b. Wide-to-long reshape

`data/monthly_sales_wide.csv` has one row per `(region, category)` with twelve separate month
columns (`month_01` ... `month_12`). Reshape it so each row instead holds exactly one
`(region, category, month, sales)` combination. Save as `part_b.csv`: `region`, `category`,
`month` (values like `month_01`), `sales`.

### c. Long-to-wide reshape with aggregation

`data/transactions.csv` is transaction-level (`transaction_id`, `region`, `category`, `quarter`,
`amount`). Produce a summary with one row per `region` and one column per `quarter`, holding the
**average** `amount` for that region/quarter (rounded to 2 decimal places). Save as
`part_c.csv`: `region`, `Q1`, `Q2`, `Q3`, `Q4`.

### d. MultiIndex + `.loc` slicing

Using `data/transactions.csv` again: build a two-level row index from `region` and `category`,
then use it (not a boolean filter) to select every row for the `'North'` region. Save as
`part_d.csv`, with all original columns restored: `region`, `category`, `transaction_id`,
`quarter`, `amount`.

### e. Explode a delimited column

`data/store_channels.csv` has one row per store, with a `channels` column holding a
comma-separated list of sales channels as a single string (e.g. `"online,retail"`). Turn it into
one row per `(store, channel)` pair. Save as `part_e.csv`: `store_id`, `region`, `channels`
(now a single channel name per row, not a list or a comma-joined string).

### f. Read a non-CSV format

`data/customer_profiles.json` holds the same kind of tabular data you've been reading from CSV
all along, just serialized differently. Load it into a normal dataframe. Save as `part_f.csv`:
`customer_id`, `name`, `tier`, `lifetime_orders`.

All six output files go in this task folder, next to `work.ipynb`.

## Notes

- Row order isn't checked for any part.
- Part (a): the two junk lines are *not* part of the header or data — skip them entirely rather
  than trying to parse them.
- Part (d) specifically wants the MultiIndex approach, even though a plain boolean filter
  (`df[df.region == 'North']`) would produce the same rows — the point is practicing the
  MultiIndex + `.loc` pattern itself, which shows up any time you need to select by a hierarchy
  of keys rather than a single condition.

Self-check everything at once:
```bash
python tools/check_task.py 016
```
Or just one part:
```bash
python tools/check_task.py 016 --part c
```
