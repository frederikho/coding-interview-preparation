"""Generate data/daily_sales.csv — daily sales for a set of stores over one year, with a few
deliberate multi-day "hot streaks" baked in (e.g. a promotion) so the gaps-and-islands query has
real, findable answers rather than relying on chance.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 91


def main():
    rng = np.random.default_rng(SEED)
    n_stores = 25
    dates = pd.date_range("2023-01-01", "2023-12-31", freq="D")

    rows = []
    for store_id in range(1, n_stores + 1):
        base = rng.uniform(800, 2000)
        noise = rng.normal(0, base * 0.12, size=len(dates))
        sales = np.clip(base + noise, 50, None)

        # ~1 in 4 stores gets a deliberate promotional streak of 5-9 consecutive elevated days,
        # placed at a random point in the year, boosted well above typical daily variation so it
        # reliably clears the "5+ consecutive days above the annual average" bar.
        if rng.random() < 0.28:
            streak_len = int(rng.integers(5, 10))
            start = int(rng.integers(10, len(dates) - streak_len - 10))
            sales[start:start + streak_len] *= rng.uniform(1.45, 1.7)

        rows.append(pd.DataFrame({
            "store_id": store_id,
            "sale_date": dates,
            "sales": sales.round(2),
        }))

    df = pd.concat(rows, ignore_index=True)
    df.to_csv("data/daily_sales.csv", index=False)
    print(f"Wrote data/daily_sales.csv, {n_stores} stores x {len(dates)} days = {len(df)} rows")


if __name__ == "__main__":
    main()
