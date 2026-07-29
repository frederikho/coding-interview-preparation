"""Generate three related tables for SQL/pandas querying practice:
customers.csv, products.csv, order_items.csv.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 7


def main():
    rng = np.random.default_rng(SEED)

    # --- customers ---
    n_customers = 120
    customers = pd.DataFrame({
        "customer_id": np.arange(1, n_customers + 1),
        "customer_name": [f"Customer_{i:04d}" for i in range(1, n_customers + 1)],
        "signup_date": pd.date_range("2023-01-01", periods=n_customers, freq="3D"),
        "segment": rng.choice(["SMB", "Mid-Market", "Enterprise"], size=n_customers, p=[0.5, 0.35, 0.15]),
    })

    # --- products ---
    categories = {
        "Electronics": ["Wireless Mouse", "USB-C Hub", "Mechanical Keyboard", "Webcam", "Monitor Stand"],
        "Office": ["Desk Lamp", "Notebook Pack", "Ergo Chair Cushion", "Whiteboard", "Pen Set"],
        "Software": ["Analytics License", "Design Suite License", "VPN Subscription"],
    }
    rows = []
    pid = 1
    for cat, names in categories.items():
        for name in names:
            rows.append((pid, name, cat, round(rng.uniform(8, 350), 2)))
            pid += 1
    products = pd.DataFrame(rows, columns=["product_id", "product_name", "category", "list_price"])

    # --- order_items (one row per line item) ---
    n_orders = 500
    order_ids = np.arange(1, n_orders + 1)
    order_customer = rng.choice(customers["customer_id"], size=n_orders)
    # skew: give ~30 customers most of the repeat business, rest are one-time buyers
    order_dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(
        rng.integers(0, 365, size=n_orders), unit="D"
    )

    items = []
    for oid, cust, odate in zip(order_ids, order_customer, order_dates):
        n_lines = rng.integers(1, 4)
        chosen_products = rng.choice(products["product_id"], size=n_lines, replace=False)
        for pid_ in chosen_products:
            list_price = products.loc[products.product_id == pid_, "list_price"].iloc[0]
            qty = int(rng.integers(1, 6))
            # small price jitter to simulate promos
            unit_price = round(float(list_price) * rng.uniform(0.85, 1.0), 2)
            items.append((oid, cust, pid_, odate, qty, unit_price))

    order_items = pd.DataFrame(
        items, columns=["order_id", "customer_id", "product_id", "order_date", "quantity", "unit_price"]
    )

    customers.to_csv("data/customers.csv", index=False)
    products.to_csv("data/products.csv", index=False)
    order_items.to_csv("data/order_items.csv", index=False)
    print(f"customers={len(customers)} products={len(products)} order_items={len(order_items)}")


if __name__ == "__main__":
    main()
