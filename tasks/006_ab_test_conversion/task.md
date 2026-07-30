# A/B test: checkout redesign conversion and order value

## Requirements

An e-commerce team ran an A/B test on a redesigned checkout page. Visitors were randomly
assigned to `control` (old page) or `treatment` (new page). For each visitor, you have whether
they converted (completed a purchase) and, if they did, their order value.

The dataset is located in the `data/ab_test.csv` file. Columns:

- `visitor_id` (type: int) — unique visitor identifier
- `group` (type: str, one of `"control"`, `"treatment"`)
- `converted` (type: int, `0` or `1`)
- `order_value` (type: float, `NaN` if the visitor did not convert)

Perform the following analysis steps using `pandas` and `scipy.stats`:

**a.** Compute the conversion rate (fraction of visitors with `converted == 1`) for each group.

**b.** Test whether the conversion rate difference between `control` and `treatment` is
statistically significant using a chi-square test of independence on the 2×2 contingency table
of `group` × `converted` (`scipy.stats.chi2_contingency`, uncorrected — i.e. `correction=False`).

**c.** Among converted visitors only, compute the mean `order_value` for each group, and test
whether the difference is statistically significant using an independent two-sample t-test
assuming equal variance (`scipy.stats.ttest_ind`, default `equal_var=True`).

**d.** Save the results as a CSV file named `summary.csv` in this task folder, with exactly these
four columns and exactly these two rows:

| metric | control_value | treatment_value | p_value |
|---|---|---|---|
| `conversion_rate` | control conversion rate | treatment conversion rate | p-value from step b |
| `avg_order_value` | control mean order value | treatment mean order value | p-value from step c |

**Round every numeric value to 4 decimal places.**

## Notes

- Tests are row- and column-order agnostic (you may reorder rows/columns), but the `metric`,
  `control_value`, `treatment_value`, `p_value` column names must match exactly, and there must
  be exactly one row per metric.
- Don't drop rows where `order_value` is `NaN` before computing the conversion rate (step a) —
  those non-converting visitors are exactly what the conversion rate needs to count. Only filter
  to converters for the order-value comparison (step c).
- This dataset is designed so that one of the two tests comes back significant and the other
  doesn't — don't assume both should tell the same story. State to yourself (not graded, but
  worth practicing) what business conclusion you'd draw from each result before moving on.

Self-check with:
```bash
python tools/check_task.py 006
```
