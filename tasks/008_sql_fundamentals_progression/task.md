# SQL fundamentals: 7-part progression from WHERE to CASE WHEN

## Requirements

Seven small parts, each drilling exactly one SQL concept, in increasing difficulty:
`WHERE` → `WHERE` + `ORDER BY` → aggregate functions → `GROUP BY` → `GROUP BY` + `HAVING` →
`JOIN` → `CASE WHEN`. All parts share the same dataset. Work through them in order in
`work.ipynb` — each one builds on the previous.

Dataset: `data/employees.csv` (`employee_id`, `first_name`, `last_name`, `department`, `salary`,
`hire_date`, `manager_id`) and, from part f onward, `data/departments.csv` (`department`,
`budget`, `location`). Using SQL (via DuckDB) for every part.

### a. WHERE

Select every employee with `salary > 90000`. Save as `part_a.csv`: `employee_id`, `first_name`,
`last_name`, `salary`.

### b. WHERE with AND/OR + ORDER BY

Select employees in `'Engineering'` **or** `'Sales'` **and** `salary > 60000` (parenthesize
carefully — `AND` binds tighter than `OR`), ordered by `salary` descending. Save as
`part_b.csv`: `employee_id`, `first_name`, `department`, `salary`.

### c. Aggregate functions

Across **all** employees: total count, average salary (rounded to 2 dp), max salary, min salary
— one row, no `GROUP BY`. Save as `part_c.csv`: `metric_set` (literal `"all_employees"`),
`total_employees`, `avg_salary`, `max_salary`, `min_salary`.

### d. GROUP BY

Per `department`: employee count and average salary (rounded to 2 dp). Save as `part_d.csv`:
`department`, `employee_count`, `avg_salary` — one row per department (all 5).

### e. GROUP BY + HAVING

Same as (d), but keep only departments with **4 or more** employees. Save as `part_e.csv`: same
three columns as (d), fewer rows.

### f. INNER JOIN

Join `employees` to `departments` on `department`, so each employee also carries that
department's `location` and `budget`. Save as `part_f.csv`: `employee_id`, `first_name`,
`department`, `location`, `budget` — one row per employee.

### g. CASE WHEN

Derive `salary_band` from `salary`: `< 70000` → `'Junior'`, `70000` to `< 95000` → `'Mid'`,
`>= 95000` → `'Senior'`. Save as `part_g.csv`: `employee_id`, `first_name`, `salary`,
`salary_band` — one row per employee.

All seven output files go in this task folder, next to `work.ipynb`.

## Notes

- Row order isn't checked for any part (grading compares content, not physical row order) — but
  still write the `ORDER BY` in part (b), that's the exercise, even though the checker can't
  enforce it directly.
- `WHERE` filters rows *before* grouping and can't reference an aggregate; `HAVING` filters
  groups *after* aggregation and can — that's the whole point of part (e).
- `CASE WHEN` conditions in part (g) are checked top to bottom, first match wins — you don't need
  to repeat the lower bound of the `Mid` range, since reaching that branch already means the
  `Junior` check failed.

Self-check everything at once:
```bash
python tools/check_task.py 008
```
Or just one part while you're working on it:
```bash
python tools/check_task.py 008 --part e
```
