"""Generate data/email_test.csv — a synthetic A/B test on a marketing email subject line.

Variant of tasks/006_.../ (same chi-square + t-test skills, new story). Control opens at ~18%,
variant at ~23% (a real, modestly-sized, statistically detectable lift). Revenue among openers
is drawn from the *same* distribution in both groups, so — like task 006 — the open-rate test
should come back significant while the revenue test should not.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 91


def main():
    rng = np.random.default_rng(SEED)
    n_per_group = 5000

    rows = []
    for group, p_open in [("control", 0.18), ("variant", 0.225)]:
        opened = rng.random(n_per_group) < p_open
        revenue = np.where(
            opened,
            np.round(rng.gamma(shape=3.0, scale=9.0, size=n_per_group), 2),
            np.nan,
        )
        rows.append(pd.DataFrame({
            "group": group,
            "opened": opened.astype(int),
            "revenue": revenue,
        }))

    df = pd.concat(rows, ignore_index=True)
    df.insert(0, "recipient_id", np.arange(1, len(df) + 1))
    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)

    df.to_csv("data/email_test.csv", index=False)
    rates = df.groupby("group")["opened"].mean()
    print(f"Wrote data/email_test.csv, n={len(df)}, open rates:\n{rates}")


if __name__ == "__main__":
    main()
