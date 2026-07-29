"""Generate data/scores.csv — deliberately mirrors the exact-I/O-contract style of the real
platform's questions (fixed input filename, fixed expected output filename, strict dtype
preservation), unlike this repo's other, more business-framed tasks.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 11


def main():
    rng = np.random.default_rng(SEED)
    n = 150

    student_id = np.arange(1001, 1001 + n)
    test_1 = rng.integers(40, 101, size=n)
    # test_2 nearly linearly dependent on test_1 (small noise) -> should be dropped
    test_2 = np.clip(test_1 + rng.normal(0, 3, size=n).round(), 0, 100).astype(int)
    test_3 = rng.integers(40, 101, size=n).astype(float)  # float so NaNs can be injected

    nan_idx = rng.choice(n, size=12, replace=False)
    test_3[nan_idx] = np.nan

    avg = (test_1 + test_2 + np.nan_to_num(test_3, nan=np.nanmean(test_3))) / 3
    exam_mark = np.select(
        [avg >= 85, avg >= 70, avg >= 55],
        [5, 4, 3],
        default=2,
    )

    df = pd.DataFrame({
        "student_id": student_id,
        "test_1": test_1,
        "test_2": test_2,
        "test_3": test_3,
        "exam_mark": exam_mark,
    })

    df.to_csv("data/scores.csv", index=False)
    print(f"Wrote data/scores.csv, n={len(df)}, test_3 NaNs={df['test_3'].isna().sum()}")


if __name__ == "__main__":
    main()
