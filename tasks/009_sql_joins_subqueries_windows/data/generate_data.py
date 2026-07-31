"""Generate data/employees.csv and data/departments.csv — a small, simple dataset for a
progressive beginner SQL drill set (one concept per part, increasing difficulty).

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 200


def main():
    rng = np.random.default_rng(SEED)

    departments = pd.DataFrame({
        "department": ["Engineering", "Sales", "Marketing", "Support", "Finance"],
        "budget": [850000, 620000, 340000, 280000, 410000],
        "location": ["Berlin", "Munich", "Berlin", "Remote", "Munich"],
    })

    n = 30
    first_names = ["Anna", "Ben", "Clara", "David", "Elena", "Felix", "Greta", "Hans",
                   "Ines", "Jonas", "Kira", "Leon", "Mira", "Noah", "Olga", "Paul",
                   "Quinn", "Rosa", "Sven", "Tara", "Uwe", "Vera", "Willi", "Xenia",
                   "Yara", "Zeno", "Aiko", "Boris", "Cora", "Dieter"]
    last_names = ["Muller", "Schmidt", "Fischer", "Weber", "Wagner", "Becker", "Hoffmann",
                  "Schulz", "Koch", "Richter"]

    employee_id = np.arange(1, n + 1)
    department = rng.choice(departments["department"], size=n, p=[0.35, 0.25, 0.15, 0.15, 0.10])
    salary = np.round(rng.uniform(42000, 118000, size=n), -2)
    hire_date = pd.to_datetime("2018-01-01") + pd.to_timedelta(
        rng.integers(0, 365 * 7, size=n), unit="D"
    )
    manager_id = rng.choice(
        np.concatenate([[np.nan], employee_id[:8]]), size=n,
        p=[0.15] + [0.85 / 8] * 8,
    )
    self_managed = manager_id == employee_id
    manager_id[self_managed] = np.nan

    employees = pd.DataFrame({
        "employee_id": employee_id,
        "first_name": rng.choice(first_names, size=n, replace=False),
        "last_name": rng.choice(last_names, size=n, replace=True),
        "department": department,
        "salary": salary,
        "hire_date": hire_date.strftime("%Y-%m-%d"),
        "manager_id": manager_id,
    })

    employees.to_csv("data/employees.csv", index=False)
    departments.to_csv("data/departments.csv", index=False)
    print(f"Wrote data/employees.csv ({len(employees)} rows), data/departments.csv ({len(departments)} rows)")


if __name__ == "__main__":
    main()
