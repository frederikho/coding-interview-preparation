# Explore a telecom churn dataset and pitch the 3 most useful signals

## Business framing

A telecom's retention team is scoping a churn-reduction initiative and wants a data scientist's
first pass before committing budget to a modeling project: what does the data actually show, and
which 2-3 factors look most worth acting on?

## Dataset

`data/churn.csv` (generate with `python data/generate_data.py`, seed=123), 2000 rows:

| column | description |
|---|---|
| `customer_id` | unique id |
| `contract_type` | `Month-to-month` / `One year` / `Two year` |
| `tenure_months` | months as a customer (0-72) |
| `internet_service` | `DSL` / `Fiber optic` / `None` |
| `tech_support` | whether the customer has a tech-support add-on |
| `num_support_calls` | support calls in the last 90 days |
| `monthly_charges` | current monthly bill |
| `total_charges` | lifetime billing to date |
| `churn` | 1 if the customer churned, 0 otherwise (target) |

## Deliverables

Work in `work.ipynb`. This is an EDA task — every plot/table should end in a one-sentence
takeaway written in markdown, not just code output.

1. **First look.** `.info()`, `.describe()`, churn rate overall, and missingness check (there
   shouldn't be any — confirm it).
2. **Univariate distributions.** Plot `tenure_months` and `monthly_charges` distributions
   (histogram or KDE). Are they skewed? Any values that look like they need attention?
3. **Churn rate by category.** For `contract_type`, `internet_service`, and `tech_support`:
   compute churn rate per category (`groupby(...)['churn'].mean()`) and visualize it (bar chart).
   Which categories stand out?
4. **Churn vs. numeric features.** For `tenure_months` and `num_support_calls`: compare their
   distributions between churned and non-churned customers (grouped boxplot or overlaid KDE per
   `churn` value). Describe the direction of the relationship in one sentence each.
5. **Correlation check.** Produce a correlation heatmap of the numeric columns (including
   `churn`). Note any surprisingly weak or strong relationships.
6. **The pitch.** In a final markdown cell, name the **3 features you'd tell the retention team
   to focus on**, ranked, each with a one-sentence justification pointing back to a specific plot
   or number above. This is the part most worth practicing — turning EDA into a business
   recommendation is exactly the skill this test rewards.

## Notes

- Don't just produce plots — the grading signal here (and in the real test) is the interpretation
  sentence attached to each one.
- Prefer bar charts over pie charts for the categorical breakdowns; it's the professional default
  and makes comparing categories easier.
