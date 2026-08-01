# A/B test: email subject line open rate and revenue per opener

> Variant of `tasks/006_.../` — same chi-square + t-test skills, new story.

## Requirements

A marketing team tested two subject lines for a promotional email. Recipients were randomly
assigned to `control` (original subject line) or `variant` (new subject line). For each
recipient, you have whether they opened the email and, if they did, the revenue attributed to
that email (from any resulting purchase).

The dataset is located in `data/email_test.csv`. Columns:

- `recipient_id` (type: int) — unique recipient identifier
- `group` (type: str, one of `"control"`, `"variant"`)
- `opened` (type: int, `0` or `1`)
- `revenue` (type: float, `NaN` if the recipient did not open the email)

Perform the following analysis steps using `pandas` and `scipy.stats`:

**a.** Compute the open rate (fraction of recipients with `opened == 1`) for each group.

**b.** Test whether the open-rate difference between `control` and `variant` is statistically
significant using a chi-square test of independence on the 2×2 contingency table of `group` ×
`opened` (`scipy.stats.chi2_contingency`, `correction=False`).

**c.** Among recipients who opened the email, compute the mean `revenue` for each group, and
test whether the difference is statistically significant using an independent two-sample t-test
assuming equal variance (`scipy.stats.ttest_ind`, default `equal_var=True`).

**d.** Save the results as a CSV file named `summary.csv` in this task folder, with exactly these
four columns and exactly these two rows:

| metric | control_value | variant_value | p_value |
|---|---|---|---|
| `open_rate` | control open rate | variant open rate | p-value from step b |
| `avg_revenue` | control mean revenue | variant mean revenue | p-value from step c |

**Round every numeric value to 4 decimal places.**

## Notes

- Tests are row- and column-order agnostic, but the `metric`, `control_value`, `variant_value`,
  `p_value` column names must match exactly, and there must be exactly one row per metric.
- Don't drop rows where `revenue` is `NaN` before computing the open rate (step a) — those
  non-opening recipients are exactly what the open rate needs to count. Only filter to openers
  for the revenue comparison (step c).
- As in the original version of this task, one of the two tests here comes back significant and
  the other doesn't — don't assume both should tell the same story.

Self-check with:
```bash
python tools/check_task.py 013
```
