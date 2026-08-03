#!/usr/bin/env python3
"""Generate the tables for task 019 (pandas as a query engine: .query()/.isin()/.between(),
NamedAgg, rolling/shift/diff/cumsum/pct_change, merge validate=/indicator=True, pivot_table).
Synthetic, seeded, small.
"""
import numpy as np
import pandas as pd

SEED = 7
OUT_DIR = "."


def main():
    rng = np.random.default_rng(SEED)

    # --- daily_sales: 3 stores x 90 days (Jan-Mar 2023).
    dates = pd.date_range("2023-01-01", "2023-03-31", freq="D")
    store_ids = [1, 2, 3]
    base_revenue = {1: 2000, 2: 1200, 3: 3000}

    rows = []
    for store_id in store_ids:
        noise = rng.normal(0, 150, size=len(dates))
        trend = np.linspace(0, 300, len(dates))
        revenue = np.round(base_revenue[store_id] + trend + noise).astype(int)
        revenue = np.clip(revenue, 200, None)
        for d, r in zip(dates, revenue):
            rows.append((d.strftime("%Y-%m-%d"), store_id, int(r)))

    daily_sales = pd.DataFrame(rows, columns=["date", "store_id", "revenue"])
    daily_sales.to_csv(f"{OUT_DIR}/daily_sales.csv", index=False)

    # --- customers: 15 real customers, plus a deliberate duplicate customer_id (data-quality
    # bug: customer_id 7 appears twice with different names) to make `validate=` matter.
    customer_ids = list(range(1, 16))
    customers = pd.DataFrame({
        "customer_id": customer_ids,
        "customer_name": [f"Customer {i}" for i in customer_ids],
    })
    dup_row = pd.DataFrame({"customer_id": [7], "customer_name": ["Customer 7 (duplicate)"]})
    customers = pd.concat([customers, dup_row], ignore_index=True)
    customers.to_csv(f"{OUT_DIR}/customers.csv", index=False)

    # --- orders: 40 orders, mostly against real customers, 3 orphaned (customer_id not in
    # customers.csv at all) to make `indicator=True` matter.
    n_orders = 40
    order_ids = np.arange(1, n_orders + 1)
    real_orders = n_orders - 3
    real_customer_ids = rng.choice(customer_ids, size=real_orders, replace=True)
    orphan_customer_ids = [97, 98, 99]
    order_customer_ids = np.concatenate([real_customer_ids, orphan_customer_ids])
    rng.shuffle(order_customer_ids)
    order_amounts = rng.integers(20, 500, size=n_orders)

    orders = pd.DataFrame({
        "order_id": order_ids,
        "customer_id": order_customer_ids,
        "order_amount": order_amounts,
    })
    orders.to_csv(f"{OUT_DIR}/orders.csv", index=False)

    print(f"daily_sales: {len(daily_sales)} rows, customers: {len(customers)} rows, orders: {len(orders)} rows")


if __name__ == "__main__":
    main()
