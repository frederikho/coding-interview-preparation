# SQL intermediate: 7-part progression from LEFT JOIN to top-N window functions

## Requirements

Picks up where `tasks/008_.../` left off. Seven parts, increasing difficulty:
`LEFT JOIN` + anti-join → self-join → subquery → CTE → correlated subquery → window function →
top-N-per-group. Same dataset as task 008 (freshly generated here, identical seed). Work through
`work.ipynb` in order.

Dataset: `data/employees.csv` (`employee_id`, `first_name`, `last_name`, `department`, `salary`,
`hire_date`, `manager_id` — note `manager_id` references another row's `employee_id`, or is
`NULL` for employees with no manager). `data/departments.csv` isn't needed for this task.

### a. LEFT JOIN + anti-join (find unmatched rows)

Find every employee who manages **nobody** — i.e. no other employee's `manager_id` points to
them. (Classic anti-join: `LEFT JOIN` the table to itself on that relationship, then keep only
rows where the join found nothing.) Save as `part_a.csv`: `employee_id`, `first_name`.

### b. Self-join

For every employee, look up their manager's name from the *same* table (join `employees` to
itself: once as the employee, once as the manager). Employees with no manager should still
appear, with a null manager name — use `LEFT JOIN`, not `INNER JOIN`, or you'll silently drop
them. Save as `part_b.csv`: `employee_id`, `employee_name`, `manager_name` — one row per
employee (30 rows), for all employees including those with no manager.

### c. Subquery in WHERE (non-correlated)

Find every employee earning more than the company-wide average salary. The average is computed
once, independent of any outer row — a non-correlated scalar subquery. Save as `part_c.csv`:
`employee_id`, `first_name`, `salary`.

### d. CTE (WITH)

Using a named CTE for each department's average salary, find departments whose average salary
exceeds the *company-wide* average salary. Save as `part_d.csv`: `department`,
`dept_avg_salary` (rounded to 2 decimal places).

### e. Correlated subquery

Find every employee earning more than **their own department's** average salary — the subquery
now depends on the outer row (`e2.department = e.department`), re-evaluating per row instead of
once. Save as `part_e.csv`: `employee_id`, `first_name`, `department`, `salary`.

### f. Window function — rank within group

For every employee, compute their salary rank *within their department* (1 = highest paid in
that department), without filtering anyone out. Save as `part_f.csv`: `employee_id`,
`department`, `salary`, `salary_rank` — all 30 employees.

### g. Top-N per group (window function + filter)

Using the same ranking idea as (f), return only the **top 2 highest earners in each department**.
Save as `part_g.csv`: `employee_id`, `first_name`, `department`, `salary`, `salary_rank`.

All seven output files go in this task folder, next to `work.ipynb`.

## Notes

- (a) and (c) both use subqueries but solve different problems — (a) is about finding *absence*
  of a match (anti-join), (c) is about comparing a value to a single computed number. Don't reach
  for a self-join in (c) or a scalar subquery in (a); each part is drilling a specific tool.
- (c) vs (e) is the key distinction in this set: a **non-correlated** subquery computes its
  result once, the same for every outer row; a **correlated** subquery re-runs once per outer
  row because it references a column from the outer query. (e) is meaningfully more expensive to
  reason about (and to execute) for exactly that reason.
- (d)'s CTE isn't strictly required — you could inline the same logic as a subquery in `FROM` —
  but writing it as a named `WITH` block is the point of this part: practice reaching for a CTE
  when a query has a natural "compute this first, then use it" shape.
- (g) reuses (f)'s window function inside a subquery, filtered by `WHERE salary_rank <= 2` in an
  outer query — window functions can't be filtered on directly in the same `SELECT` that defines
  them, same rule as in `tasks/002_.../`.

Self-check everything at once:
```bash
python tools/check_task.py 009
```
Or just one part while you're working on it:
```bash
python tools/check_task.py 009 --part e
```
