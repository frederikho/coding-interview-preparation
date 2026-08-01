# SQL intermediate (coffee shop variant): LEFT JOIN to top-N window functions

> Variant of `tasks/009_.../` — same 7-part skill ladder (`LEFT JOIN`/anti-join → self-join →
> subquery → CTE → correlated subquery → window function → top-N-per-group), new story: a coffee
> shop loyalty program with customer referrals in place of an employee/manager hierarchy.

## Requirements

Dataset: `data/customers.csv` — `customer_id`, `name`, `home_store` (one of `Downtown`,
`Uptown`, `Riverside`, `Airport`, `Mall`), `total_spent` (float), `signup_date`, `referred_by`
(references another row's `customer_id`, or `NULL` if the customer wasn't referred). Using SQL
(via DuckDB) for every part. Each starter cell in `work.ipynb` already has the `.to_csv(...)`
call written — just fill in the query.

### a. LEFT JOIN + anti-join (find unmatched rows)

Find every customer who has referred **nobody** — i.e. no other customer's `referred_by` points
to them. Save as `part_a.csv`: `customer_id`, `name`.

### b. Self-join

For every customer, look up their referrer's name from the *same* table. Customers with no
referrer should still appear, with a null referrer name — use `LEFT JOIN`. Save as `part_b.csv`:
`customer_id`, `customer_name`, `referrer_name` — one row per customer (30 rows).

### c. Subquery in WHERE (non-correlated)

Find every customer who has spent more than the company-wide average `total_spent`. Save as
`part_c.csv`: `customer_id`, `name`, `total_spent`.

### d. CTE (WITH)

Using a named CTE for each store's average `total_spent`, find stores whose average exceeds the
company-wide average. Save as `part_d.csv`: `home_store`, `avg_spent` (rounded to 2 decimal
places).

### e. Correlated subquery

Find every customer who has spent more than **their own store's** average `total_spent`. Save as
`part_e.csv`: `customer_id`, `name`, `home_store`, `total_spent`.

### f. Window function — rank within group

For every customer, compute their spend rank *within their home store* (1 = highest spender at
that store), without filtering anyone out. Save as `part_f.csv`: `customer_id`, `home_store`,
`total_spent`, `spend_rank` — all 30 customers.

### g. Top-N per group

Using the same ranking idea as (f), return only the **top 2 highest spenders at each store**.
Save as `part_g.csv`: `customer_id`, `name`, `home_store`, `total_spent`, `spend_rank`.

All seven output files go in this task folder, next to `work.ipynb`.

## Notes

- (a) is about finding *absence* of a match (anti-join); (c) is about comparing a value to a
  single computed number. Different tools for different problems, even though both involve a
  subquery-shaped idea.
- (c) vs (e): a **non-correlated** subquery computes its result once, the same for every outer
  row; a **correlated** subquery references a column from the outer query (`c2.home_store =
  c.home_store`) and conceptually re-runs per row.
- (g) reuses (f)'s window function inside a subquery, filtered by `WHERE spend_rank <= 2` in an
  outer query — window functions can't be filtered on directly in the same `SELECT` that defines
  them.

Self-check everything at once:
```bash
python tools/check_task.py 015
```
Or just one part:
```bash
python tools/check_task.py 015 --part e
```
