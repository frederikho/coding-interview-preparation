"""Generate data/orders_raw.csv — a deliberately messy retail orders export.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 42


def main():
    rng = np.random.default_rng(SEED)
    n = 600

    regions_clean = ["North", "South", "East", "West"]
    region_variants = {
        "North": ["North", "north", " North", "NORTH"],
        "South": ["South", "south", "Sth", "South "],
        "East": ["East", "east", "EAST"],
        "West": ["West", "west", " west "],
    }
    region_choice = rng.choice(regions_clean, size=n)
    region = [rng.choice(region_variants[r]) for r in region_choice]

    unit_price = rng.gamma(shape=4.0, scale=8.0, size=n).round(2)
    unit_price_str = [f"${p:,.2f}" for p in unit_price]

    quantity = rng.integers(1, 12, size=n)

    discount_pct = rng.choice([0, 5, 10, 15, 20], size=n, p=[0.4, 0.2, 0.2, 0.15, 0.05])
    discount_str = [f"{d}%" for d in discount_pct]

    total_amount = (unit_price * quantity * (1 - discount_pct / 100)).round(2)

    # inject outliers: a few orders with an obviously wrong total (data entry error, x100)
    outlier_idx = rng.choice(n, size=6, replace=False)
    total_amount[outlier_idx] = total_amount[outlier_idx] * 100

    # order_date: mix of formats
    base_dates = pd.date_range("2025-01-01", periods=n, freq="7h")
    date_formats = ["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"]
    order_date = [
        d.strftime(rng.choice(date_formats)) for d in base_dates
    ]

    customer_name = [f"Customer_{i:04d}" for i in rng.integers(1, 250, size=n)]

    status = rng.choice(
        ["Completed", "completed", "Cancelled", "Pending", "COMPLETED"],
        size=n, p=[0.55, 0.1, 0.1, 0.15, 0.1],
    )

    df = pd.DataFrame({
        "order_id": np.arange(1, n + 1),
        "customer_name": customer_name,
        "region": region,
        "order_date": order_date,
        "quantity": quantity,
        "unit_price": unit_price_str,
        "discount_pct": discount_str,
        "total_amount": total_amount,
        "status": status,
    })

    # missing values: not-at-random on total_amount (more likely when status is Cancelled),
    # plus a chunk of plain-random missingness on unit_price and region
    cancelled_mask = df["status"].str.lower().eq("cancelled")
    miss_total = cancelled_mask & (rng.random(n) < 0.6)
    df.loc[miss_total, "total_amount"] = np.nan

    miss_price_idx = rng.choice(n, size=25, replace=False)
    df.loc[miss_price_idx, "unit_price"] = np.nan

    miss_region_idx = rng.choice(n, size=15, replace=False)
    df.loc[miss_region_idx, "region"] = np.nan

    # duplicate rows (exact dupes of a few orders, simulating a double-export)
    dupes = df.sample(n=10, random_state=SEED)
    df = pd.concat([df, dupes], ignore_index=True)

    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)
    df.to_csv("data/orders_raw.csv", index=False)
    print(f"Wrote data/orders_raw.csv with {len(df)} rows")


if __name__ == "__main__":
    main()
