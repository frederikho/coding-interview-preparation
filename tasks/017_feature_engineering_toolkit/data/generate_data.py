"""Generate data/customers.csv — a small customer-signups dataset for a feature-engineering /
imputation drill set: date features, durations, binning, IQR outlier clipping, a generic
(non-groupwise) imputer, ordinal encoding, and min-max scaling.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 727


def main():
    rng = np.random.default_rng(SEED)
    n = 60

    customer_id = np.arange(1, n + 1)
    signup_date = pd.to_datetime("2023-01-01") + pd.to_timedelta(
        rng.integers(0, 365 * 2, size=n), unit="D"
    )
    days_to_purchase = rng.integers(0, 45, size=n)
    first_purchase_date = signup_date + pd.to_timedelta(days_to_purchase, unit="D")

    age = rng.integers(18, 75, size=n)

    annual_spend = np.round(rng.gamma(shape=4, scale=140, size=n), 2)
    # a handful of genuine outliers (VIP customers with unusually high spend)
    outlier_idx = rng.choice(n, size=4, replace=False)
    annual_spend[outlier_idx] = annual_spend[outlier_idx] * 6

    tiers = rng.choice(
        ["Bronze", "Silver", "Gold", "Platinum"], size=n, p=[0.4, 0.3, 0.2, 0.1]
    )

    df = pd.DataFrame({
        "customer_id": customer_id,
        "signup_date": signup_date.strftime("%Y-%m-%d"),
        "first_purchase_date": first_purchase_date.strftime("%Y-%m-%d"),
        "age": age,
        "annual_spend": annual_spend,
        "loyalty_tier": tiers,
    })

    # missing annual_spend for a handful of customers
    missing_idx = rng.choice(n, size=6, replace=False)
    df.loc[missing_idx, "annual_spend"] = np.nan

    df.to_csv("data/customers.csv", index=False)
    print(f"Wrote data/customers.csv, n={len(df)}, missing annual_spend={df['annual_spend'].isna().sum()}")


if __name__ == "__main__":
    main()
