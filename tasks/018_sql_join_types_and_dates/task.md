# SQL joins and dates: RIGHT/FULL/CROSS JOIN, 3-table joins, date-bucketed counting

## Requirements

Five parts drilling SQL tools this repo hadn't covered yet: `RIGHT JOIN`, `FULL OUTER JOIN`,
`CROSS JOIN`, a single query joining 3+ tables, and date-bucketed conditional counting. Each
part names the join type or date tool it's testing (that's the point being drilled) but not the
query shape — work that out yourself. `work.ipynb` states the desired outcome for each part.

Dataset (all in `data/`):
- `regions.csv`: `region_id`, `region_name` — 6 regions. Only 4 of them (ids 1-4) have any
  clients; regions 5 and 6 exist with zero clients on purpose.
- `clients.csv`: `client_id`, `client_name`, `region_id`, `signup_date` — 18 clients. Five of
  them have zero projects on purpose.
- `projects.csv`: `project_id`, `client_id`, `project_name`, `budget`, `start_date`, `end_date`,
  `status` — 30 projects, all with `start_date` in 2023. Three of them (`project_id` 28-30)
  reference a `client_id` that does not exist in `clients.csv` at all — a deliberate orphaned
  foreign key, i.e. a data-quality issue.

### a. RIGHT JOIN

Using `RIGHT JOIN`, list every region together with each client assigned to it, including
regions with **zero clients** — they must still appear. For a region with no clients, output
`client_id` as `-1` and `client_name` as `'No clients'` (nothing should be null). Save as
`part_a.csv`: `region_id`, `region_name`, `client_id`, `client_name` — 20 rows (18 real client
rows + 2 empty-region rows).

### b. FULL OUTER JOIN

Using `FULL OUTER JOIN` between `clients` and `projects` (on `client_id`), produce one row per
matched or unmatched pairing in either direction: clients with no projects, and projects whose
`client_id` doesn't match any client. Fill anything that would otherwise be null: `client_id` →
`-1`, `client_name` → `'Unknown client'`, `project_id` → `-1`, `project_name` → `'No project'`.
Save as `part_b.csv`: `client_id`, `client_name`, `project_id`, `project_name` — 35 rows total.

### c. CROSS JOIN

Using `CROSS JOIN`, produce a grid of every region (all 6, including the two with no clients)
paired with every quarter of 2023 (`'2023-Q1'` through `'2023-Q4'`). Save as `part_c.csv`:
`region_id`, `region_name`, `quarter` — 24 rows (6 regions × 4 quarters).

### d. Single-query 3-table join

In **one query**, joining `projects`, `clients`, and `regions` together, return each project's
own info plus its client's name and its region's name. Save as `part_d.csv`: `project_id`,
`project_name`, `client_name`, `region_name`, `budget` — 27 rows (the 3 orphaned projects from
(b) won't have a client or region to attach to).

### e. Date-bucketed conditional counting

Per quarter of 2023, count how many projects meet **both** conditions: `budget > 50000` and a
duration (`end_date - start_date`) of more than 90 days. A quarter with zero qualifying
projects should not appear in the output at all. Save as `part_e.csv`: `quarter` (formatted
like `'2023-Q1'`), `matching_project_count`.

All five output files go in this task folder, next to `work.ipynb`.

## Notes

- (a): `RIGHT JOIN` and `LEFT JOIN` are mirror images of each other — the point here is fluency
  with the `RIGHT JOIN` keyword itself, since real schemas aren't always written in the table
  order you'd prefer.
- (b) is the only part where unmatched rows from **both** sides can show up in one result —
  that's what sets `FULL OUTER JOIN` apart from `LEFT`/`RIGHT`.
- (c): look for what's missing from the usual join setup before reaching for your usual tool.
- (d): this should read as one `FROM` clause chaining both joins, not two separate 2-table
  queries stitched together outside SQL.
- (e): think about what order a `WHERE` filter and a `GROUP BY` run in.

Self-check everything at once:
```bash
python tools/check_task.py 018
```
Or just one part while you're working on it:
```bash
python tools/check_task.py 018 --part c
```
