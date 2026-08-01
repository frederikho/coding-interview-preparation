"""Generate data/inventory.csv — a small, exact-I/O-contract-style messy inventory feed.

Variant of tasks/005_.../ (same dtype-preservation + collinear-column skills), extended with two
more steps (percent-string parsing, invalid-row filtering) since the original was very short.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 77


def main():
    rng = np.random.default_rng(SEED)
    n = 180

    product_id = np.arange(2001, 2001 + n)
    unit_cost = np.round(rng.uniform(2, 80, size=n), 2)
    # unit_price is nearly linearly dependent on unit_cost (small margin noise) -> collinear, drop it
    unit_price = np.round(unit_cost * rng.uniform(1.3, 1.5, size=n), 2)
    discount_pct = rng.choice([0, 5, 10, 15, 20], size=n, p=[0.4, 0.2, 0.2, 0.1, 0.1])
    discount_str = [f"{d}%" for d in discount_pct]

    stock_count = rng.integers(0, 500, size=n).astype(float)
    nan_idx = rng.choice(n, size=14, replace=False)
    stock_count[nan_idx] = np.nan

    units_sold = rng.integers(0, 300, size=n)
    # a handful of negative units_sold: data-entry errors (a return processed as a negative sale)
    bad_idx = rng.choice(n, size=9, replace=False)
    units_sold = units_sold.astype(int)
    units_sold[bad_idx] = -rng.integers(1, 50, size=len(bad_idx))

    df = pd.DataFrame({
        "product_id": product_id,
        "stock_count": stock_count,
        "unit_cost": unit_cost,
        "unit_price": unit_price,
        "discount_pct": discount_str,
        "units_sold": units_sold,
    })

    df.to_csv("data/inventory.csv", index=False)
    print(f"Wrote data/inventory.csv, n={len(df)}, NaN stock_count={df['stock_count'].isna().sum()}, "
          f"negative units_sold={(df['units_sold'] < 0).sum()}")


if __name__ == "__main__":
    main()
