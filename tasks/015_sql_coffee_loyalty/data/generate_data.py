"""Generate data/customers.csv — a small dataset for an intermediate SQL drill series. Variant
of tasks/009_.../ (same skill ladder: LEFT JOIN/anti-join -> top-N window functions), new story:
a coffee shop loyalty program with customer referrals in place of an employee/manager hierarchy.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 600


def main():
    rng = np.random.default_rng(SEED)
    n = 30

    stores = ["Downtown", "Uptown", "Riverside", "Airport", "Mall"]
    first_names = ["Ava", "Ben", "Cleo", "Dev", "Ella", "Finn", "Gia", "Hugo",
                   "Iris", "Jack", "Kya", "Liam", "Mona", "Nico", "Opal", "Pia",
                   "Quinn", "Remy", "Sara", "Theo", "Uma", "Vik", "Wren", "Xavi",
                   "Yui", "Zane", "Amara", "Beau", "Cass", "Drew"]

    customer_id = np.arange(1, n + 1)
    home_store = rng.choice(stores, size=n, p=[0.3, 0.25, 0.2, 0.15, 0.1])
    total_spent = np.round(rng.uniform(15, 480, size=n), 2)
    signup_date = pd.to_datetime("2023-01-01") + pd.to_timedelta(
        rng.integers(0, 365 * 2, size=n), unit="D"
    )
    referred_by = rng.choice(
        np.concatenate([[np.nan], customer_id[:8]]), size=n,
        p=[0.15] + [0.85 / 8] * 8,
    )
    self_referred = referred_by == customer_id
    referred_by[self_referred] = np.nan

    customers = pd.DataFrame({
        "customer_id": customer_id,
        "name": rng.choice(first_names, size=n, replace=False),
        "home_store": home_store,
        "total_spent": total_spent,
        "signup_date": signup_date.strftime("%Y-%m-%d"),
        "referred_by": referred_by,
    })

    customers.to_csv("data/customers.csv", index=False)
    print(f"Wrote data/customers.csv ({len(customers)} rows)")


if __name__ == "__main__":
    main()
