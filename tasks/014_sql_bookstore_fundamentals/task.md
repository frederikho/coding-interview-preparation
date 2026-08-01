# SQL fundamentals (bookstore variant): 7-part progression from WHERE to CASE WHEN

> Variant of `tasks/008_.../` — same 7-part skill ladder (`WHERE` → `WHERE` + `ORDER BY` →
> aggregates → `GROUP BY` → `GROUP BY` + `HAVING` → `JOIN` → `CASE WHEN`), new story and dataset.

## Requirements

Dataset: `data/books.csv` (`book_id`, `title`, `author`, `genre`, `price`, `stock_quantity`,
`publisher`, `published_year`) and, from part f onward, `data/publishers.csv` (`publisher`,
`country`, `founded_year`). Using SQL (via DuckDB) for every part. Work through `work.ipynb` in
order — each part's starter cell already has the `.to_csv(...)` call written; just fill in the
query.

### a. WHERE

Select every book with `price > 25`. Save as `part_a.csv`: `book_id`, `title`, `genre`, `price`.

### b. WHERE with AND/OR + ORDER BY

Select books in `'Sci-Fi'` **or** `'Mystery'` **and** `price > 15` (parenthesize the `OR`
carefully), ordered by `price` descending. Save as `part_b.csv`: `book_id`, `title`, `genre`,
`price`.

### c. Aggregate functions

Across **all** books: total count, average price (rounded to 2 dp), max price, min price — one
row, no `GROUP BY`. Save as `part_c.csv`: `metric_set` (literal `"all_books"`), `total_books`,
`avg_price`, `max_price`, `min_price`.

### d. GROUP BY

Per `genre`: book count and average price (rounded to 2 dp). Save as `part_d.csv`: `genre`,
`book_count`, `avg_price` — one row per genre (all 5).

### e. GROUP BY + HAVING

Same as (d), but keep only genres with **5 or more** books. Save as `part_e.csv`: same three
columns as (d), fewer rows.

### f. INNER JOIN

Join `books` to `publishers` on `publisher`, so each book also carries that publisher's
`country` and `founded_year`. Save as `part_f.csv`: `book_id`, `title`, `genre`, `country`,
`founded_year` — one row per book.

### g. CASE WHEN

Derive `price_band` from `price`: `< 15` → `'Budget'`, `15` to `< 30` → `'Standard'`, `>= 30` →
`'Premium'`. Save as `part_g.csv`: `book_id`, `title`, `price`, `price_band` — one row per book.

All seven output files go in this task folder, next to `work.ipynb`.

## Notes

- Row order isn't checked for any part.
- `WHERE` filters rows before grouping and can't reference an aggregate; `HAVING` filters groups
  after aggregation and can — the point of part (e).
- `CASE WHEN` conditions in part (g) are checked top to bottom, first match wins.

Self-check everything at once:
```bash
python tools/check_task.py 014
```
Or just one part:
```bash
python tools/check_task.py 014 --part e
```
