"""Generate data/signups_raw.csv — a deliberately messy gym membership signups export.

Same shape of problems as tasks/001_.../ (missing values, mixed formats, outliers, duplicates)
but a different story/dataset — variant for repeat practice.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 314


def main():
    rng = np.random.default_rng(SEED)
    n = 550

    plans_clean = ["Basic", "Standard", "Premium", "Family"]
    plan_variants = {
        "Basic": ["Basic", "basic", " Basic", "BASIC"],
        "Standard": ["Standard", "standard", "Std", "Standard "],
        "Premium": ["Premium", "premium", "PREMIUM"],
        "Family": ["Family", "family", " family "],
    }
    plan_choice = rng.choice(plans_clean, size=n, p=[0.35, 0.3, 0.2, 0.15])
    membership_type = [rng.choice(plan_variants[p]) for p in plan_choice]

    base_fee = {"Basic": 25.0, "Standard": 40.0, "Premium": 65.0, "Family": 90.0}
    monthly_fee = np.array([base_fee[p] for p in plan_choice]) + rng.normal(0, 2, size=n)
    monthly_fee = monthly_fee.round(2)
    monthly_fee_str = [f"${f:,.2f}" for f in monthly_fee]

    discount_pct = rng.choice([0, 10, 15, 20, 25], size=n, p=[0.45, 0.2, 0.15, 0.1, 0.1])
    discount_str = [f"{d}%" for d in discount_pct]

    total_first_payment = (monthly_fee * (1 - discount_pct / 100)).round(2)
    outlier_idx = rng.choice(n, size=7, replace=False)
    total_first_payment[outlier_idx] = total_first_payment[outlier_idx] * 100

    signup_formats = ["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y"]
    base_dates = pd.date_range("2025-02-01", periods=n, freq="9h")
    signup_date = [d.strftime(rng.choice(signup_formats)) for d in base_dates]

    member_name = [f"Member_{i:04d}" for i in rng.integers(1, 400, size=n)]

    status = rng.choice(
        ["Active", "active", "Cancelled", "Frozen", "ACTIVE"],
        size=n, p=[0.5, 0.12, 0.13, 0.15, 0.1],
    )

    df = pd.DataFrame({
        "signup_id": np.arange(1, n + 1),
        "member_name": member_name,
        "membership_type": membership_type,
        "signup_date": signup_date,
        "monthly_fee": monthly_fee_str,
        "discount_pct": discount_str,
        "total_first_payment": total_first_payment,
        "status": status,
    })

    # missing total_first_payment, more likely for cancelled signups (not at random)
    cancelled_mask = df["status"].str.lower().eq("cancelled")
    miss_total = cancelled_mask & (rng.random(n) < 0.55)
    df.loc[miss_total, "total_first_payment"] = np.nan

    miss_fee_idx = rng.choice(n, size=22, replace=False)
    df.loc[miss_fee_idx, "monthly_fee"] = np.nan

    miss_plan_idx = rng.choice(n, size=12, replace=False)
    df.loc[miss_plan_idx, "membership_type"] = np.nan

    dupes = df.sample(n=9, random_state=SEED)
    df = pd.concat([df, dupes], ignore_index=True)

    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)
    df.to_csv("data/signups_raw.csv", index=False)
    print(f"Wrote data/signups_raw.csv with {len(df)} rows")


if __name__ == "__main__":
    main()
