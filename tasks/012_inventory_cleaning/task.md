# Inventory feed: dtype trap, collinear column, percent parsing, invalid rows

> Variant of `tasks/005_.../` — same dtype-preservation and collinear-column skills, plus two
> extra steps (the original was very short).

## Requirements

You're given a small product inventory export. Columns of `data/inventory.csv`:

- `product_id` (type: int) — unique product identifier
- `stock_count` (type: int) — units currently in stock
- `unit_cost` (type: float) — cost to the business per unit
- `unit_price` (type: float) — sale price per unit
- `discount_pct` (type: str, e.g. `"10%"`) — current promotional discount
- `units_sold` (type: int) — units sold this period

Perform the following steps using any of `pandas`, `numpy`, `scikit-learn`:

**a.** Some results from `stock_count` were not recorded correctly and contain `NaN` values.
Drop all rows that contain a `NaN` in `stock_count`.

**b.** `unit_price` is nearly linearly dependent on `unit_cost` (both express essentially the
same information — cost with a near-constant markup). To exclude the dependency effect, drop the
`unit_price` column entirely.

**c.** Convert `discount_pct` to a numeric column (`float`), stripping the `%` sign.

**d.** Some rows have a **negative** `units_sold` — a data-entry error (a return incorrectly
logged as a negative sale rather than adjusted separately). Drop every row where `units_sold` is
negative.

**e.** Save the result as a CSV file named `processed_inventory.csv` in this task folder.

## Notes

- Tests are column- and row-order agnostic — reorder either however you like.
- Datatypes must match the original spec exactly for tests to pass: a `float` column is
  considered different from an `int` column even when the values happen to be whole numbers.
  Watch `stock_count` in particular — dropping its `NaN` rows does not, by itself, restore it to
  `int`.
- Do the steps in the order given (a → b → c → d) — later steps don't depend on earlier ones in
  a way that would change the final answer if reordered *among themselves*, except that (a) must
  happen before you'd otherwise try to cast `stock_count` to `int`.

This question supports partial scoring. Self-check with:
```bash
python tools/check_task.py 012
```
