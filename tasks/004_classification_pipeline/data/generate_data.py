"""Generate data/churn.csv — same generator (same seed) as task 003, deliberately: this task
picks up modeling where task 003's EDA left off, on the same dataset. Kept as a standalone copy
so this task folder works without depending on another task folder.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 123


def main():
    rng = np.random.default_rng(SEED)
    n = 2000

    contract_type = rng.choice(
        ["Month-to-month", "One year", "Two year"], size=n, p=[0.55, 0.25, 0.20]
    )
    tenure_months = np.clip(rng.exponential(scale=24, size=n), 0, 72).round().astype(int)
    internet_service = rng.choice(["DSL", "Fiber optic", "None"], size=n, p=[0.35, 0.45, 0.20])
    tech_support = rng.choice(["Yes", "No"], size=n, p=[0.35, 0.65])
    num_support_calls = rng.poisson(lam=1.5, size=n)
    monthly_charges = np.round(
        20 + rng.normal(0, 5, size=n)
        + np.where(internet_service == "Fiber optic", 35, 0)
        + np.where(internet_service == "DSL", 15, 0)
        + np.where(tech_support == "Yes", 8, 0),
        2,
    )
    monthly_charges = np.clip(monthly_charges, 15, None)
    total_charges = np.round(monthly_charges * tenure_months * rng.uniform(0.95, 1.0, size=n), 2)

    # true churn probability driven by a handful of real signals (this is the "answer key" for EDA)
    logit = (
        -1.2
        + np.where(contract_type == "Month-to-month", 1.6, 0.0)
        + np.where(contract_type == "One year", 0.3, 0.0)
        - 0.03 * tenure_months
        + 0.25 * num_support_calls
        + np.where(tech_support == "No", 0.5, 0.0)
        + 0.01 * (monthly_charges - 60)
    )
    p_churn = 1 / (1 + np.exp(-logit))
    churn = (rng.random(n) < p_churn).astype(int)

    df = pd.DataFrame({
        "customer_id": np.arange(1, n + 1),
        "contract_type": contract_type,
        "tenure_months": tenure_months,
        "internet_service": internet_service,
        "tech_support": tech_support,
        "num_support_calls": num_support_calls,
        "monthly_charges": monthly_charges,
        "total_charges": total_charges,
        "churn": churn,
    })

    df.to_csv("data/churn.csv", index=False)
    print(f"Wrote data/churn.csv, n={len(df)}, churn_rate={df['churn'].mean():.2%}")


if __name__ == "__main__":
    main()
