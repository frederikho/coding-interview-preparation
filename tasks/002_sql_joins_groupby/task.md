# Top products, running revenue, and repeat customers (SQL + pandas)

## Business framing

A B2B supplier's sales ops team wants a handful of standard reporting cuts out of their order
data ahead of a quarterly review: which products carry each category, how revenue is trending
month to month, and which customers are one-time buyers vs. repeat business.

## Dataset

Three CSVs in `data/` (generate with `python data/generate_data.py`, seed=7), queryable as real
SQL tables via DuckDB (`import duckdb; duckdb.sql("SELECT * FROM 'data/customers.csv'")`, or
register them as views — see `work.ipynb`):

- `customers.csv`: `customer_id, customer_name, signup_date, segment`
- `products.csv`: `product_id, product_name, category, list_price`
- `order_items.csv`: one row per order line — `order_id, customer_id, product_id, order_date,
  quantity, unit_price`

## Deliverables

Work in `work.ipynb`. Do **parts 1-3 in SQL** (via DuckDB) and **part 4 in pandas**, so you drill
both — that split mirrors the real test having a dedicated SQL section plus a separate pandas
section.

1. **Top 2 products by revenue within each category.** Revenue = `quantity * unit_price`.
   Return columns `category, product_name, revenue, rank_in_category`, one row per (category,
   rank). Use a window function — no manual per-category filtering in Python.
2. **Running (cumulative) monthly revenue for 2024.** Return `month, monthly_revenue,
   running_total`, one row per calendar month, ordered chronologically. Use `SUM(...) OVER
   (ORDER BY month)`.
3. **Customers who bought "Software" products but never "Electronics" products.** Return
   `customer_id, customer_name`. This is the classic "bought A but not B" anti-join pattern —
   don't solve it with a Python set difference, write it as SQL (`NOT IN` / `NOT EXISTS` / anti
   `LEFT JOIN`).
4. **In pandas**, without SQL: compute the repeat-customer rate — the percentage of customers
   with more than one distinct `order_id` — overall and broken out by `segment`. Return a
   dataframe `repeat_rate` indexed by `segment` (plus an `"Overall"` row) with a `repeat_rate_pct`
   column.

## Notes

- Part 1's "no manual per-category filtering" constraint is the point: this is exactly the
  top-N-per-group pattern that shows up constantly in real SQL interview questions.
- For part 3, think about what "bought Software" and "never bought Electronics" mean as sets of
  `customer_id`s, then express that directly as a join/subquery — don't compute it in pandas and
  call it a SQL answer.
