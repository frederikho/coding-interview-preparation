# Clean a messy gym membership signups export

> Variant of `tasks/001_.../` — same skills (missing data, duplicates, type conversion,
> outliers), new story and dataset. If you've done 001, this should feel familiar but not
> identical: the specific columns, thresholds, and recompute formula are all different.

## Business framing

A gym chain's front-desk signup system exports data inconsistently across locations. The
finance team wants a trustworthy `total_first_payment` per signup before it goes into this
month's revenue reconciliation — the raw export has typos, mixed formats, and a few rows that
look like data-entry errors.

## Dataset

`data/signups_raw.csv` (generate with `python data/generate_data.py`, seed=314), ~559 rows:

| column | raw type | issue(s) |
|---|---|---|
| `signup_id` | int | a handful of exact duplicate rows exist |
| `member_name` | str | clean |
| `membership_type` | str | inconsistent casing/whitespace/abbreviation (`" Basic"`, `"Std"`, `"family"`, ...), ~2% missing |
| `signup_date` | str | three different date formats mixed together |
| `monthly_fee` | str | currency-formatted (`"$40.13"`), ~4% missing |
| `discount_pct` | str | percent-formatted (`"15%"`) |
| `total_first_payment` | float | ~7% missing, **not at random** (correlates with status), plus a handful of extreme outliers (~100x too large) |
| `status` | str | inconsistent casing (`"Active"`, `"ACTIVE"`, `"active"`) |

## Deliverables

Work in `work.ipynb`. Produce a function `clean_signups(path) -> pd.DataFrame` that returns a
dataframe `signups_clean` with:

1. `membership_type` and `status` normalized to a single consistent casing/spelling per category
   (4 membership types, 3 statuses).
2. Exact duplicate rows removed.
3. `signup_date` parsed into a proper `datetime64` column, regardless of the original format.
4. `monthly_fee` and `discount_pct` converted to numeric (`float`), stripped of `$`/`%`/`,`.
5. Missing `monthly_fee`: impute using the median fee **within the same membership type** (not
   the global median).
6. Missing `total_first_payment`: recompute it from `monthly_fee * (1 - discount_pct/100)`
   rather than dropping or imputing blindly — explain in a markdown cell why this is possible
   here and wouldn't always be.
7. Outliers in `total_first_payment`: detect rows where the recomputed and raw value disagree by
   more than 10x (a proxy for the injected data-entry errors), and correct them using the
   recomputed value. Report how many rows this affected.
8. A short markdown summary: how many rows were dropped/changed, and one sentence on which issue
   would most distort a naive `SUM(total_first_payment)` if left unfixed.

## Notes

- Don't drop rows just because `total_first_payment` was originally missing/wrong — recomputing
  is possible and better here since you have the inputs.
- Membership-type-wise imputation for `monthly_fee` is deliberate: fees genuinely differ by plan
  tier in this dataset, so a global median would be a worse estimate.
