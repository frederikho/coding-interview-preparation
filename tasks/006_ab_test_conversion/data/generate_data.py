"""Generate data/ab_test.csv — a synthetic A/B test on a checkout page redesign.

Control converts at ~12%, treatment at ~15% (a real, modestly-sized, statistically detectable
lift given the sample size). Order value among converters is deliberately drawn from the *same*
distribution in both groups, so the conversion-rate test should come back significant while the
order-value test should not — a common, easy-to-misread real result pattern.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 55


def main():
    rng = np.random.default_rng(SEED)
    n_per_group = 5000

    rows = []
    for group, p_convert in [("control", 0.11), ("treatment", 0.145)]:
        converted = rng.random(n_per_group) < p_convert
        order_value = np.where(
            converted,
            np.round(rng.gamma(shape=6.0, scale=12.0, size=n_per_group), 2),
            np.nan,
        )
        rows.append(pd.DataFrame({
            "group": group,
            "converted": converted.astype(int),
            "order_value": order_value,
        }))

    df = pd.concat(rows, ignore_index=True)
    df.insert(0, "visitor_id", np.arange(1, len(df) + 1))
    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)

    df.to_csv("data/ab_test.csv", index=False)
    rates = df.groupby("group")["converted"].mean()
    print(f"Wrote data/ab_test.csv, n={len(df)}, conversion rates:\n{rates}")


if __name__ == "__main__":
    main()
