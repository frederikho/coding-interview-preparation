#!/usr/bin/env python3
"""Self-grade a submission against a task's expected output, for tasks with an exact,
byte-for-byte-checkable I/O contract (meta.yaml has a `check:` block with `enabled: true`).

Mirrors the platform's "partial scoring per step" — each check below is independent and reports
its own pass/fail, rather than one all-or-nothing diff.

    python tools/check_task.py 005
    python tools/check_task.py 005 --submission path/to/other.csv

Not every task has this — open-ended EDA/ML tasks are graded by judgment, not by matching one
correct output, and have no `check:` block.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent.parent


def find_folder(base: Path, task_ref: str) -> Path:
    matches = [
        d for d in base.iterdir()
        if d.is_dir() and (d.name == task_ref or d.name.split("_")[0] == task_ref.zfill(3))
    ]
    if not matches:
        sys.exit(f"error: no task matching '{task_ref}' under {base}")
    if len(matches) > 1:
        sys.exit(f"error: ambiguous match for '{task_ref}': {[m.name for m in matches]}")
    return matches[0]


def report(label: str, ok: bool, detail: str = "") -> bool:
    status = "PASS" if ok else "FAIL"
    line = f"[{status}] {label}"
    if detail and not ok:
        line += f" — {detail}"
    print(line)
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("task", help="Task id or folder name, e.g. '005' or '005_scores_...'")
    parser.add_argument("--submission", default=None, help="Path to your output CSV (default: from meta.yaml's check.output_file, inside the task folder)")
    args = parser.parse_args()

    task_dir = find_folder(ROOT / "tasks", args.task)
    meta = yaml.safe_load((task_dir / "meta.yaml").read_text()) or {}
    check_cfg = meta.get("check") or {}
    if not check_cfg.get("enabled"):
        sys.exit(f"error: {task_dir.name} has no autograder — this task is graded by judgment, not exact match")

    output_file = check_cfg["output_file"]
    # key_column may be a single column name or a comma-separated composite key, e.g.
    # "store_id,start_date" for tasks where no single column is unique per row.
    key_columns = [c.strip() for c in str(check_cfg["key_column"]).split(",")]
    submission_path = Path(args.submission) if args.submission else task_dir / output_file

    sol_dir = ROOT / "solutions" / task_dir.name
    expected_path = sol_dir / "expected" / output_file

    if not submission_path.exists():
        sys.exit(f"error: submission not found at {submission_path} — did you write your output there?")
    if not expected_path.exists():
        sys.exit(f"error: no expected output at {expected_path} (this task is misconfigured)")

    submission = pd.read_csv(submission_path)
    expected = pd.read_csv(expected_path)

    results = []

    # 1. column set
    exp_cols, sub_cols = set(expected.columns), set(submission.columns)
    ok = exp_cols == sub_cols
    detail = f"expected columns {sorted(exp_cols)}, got {sorted(sub_cols)}"
    results.append(report("columns match", ok, detail))
    if not ok:
        print("\nStopping further checks — fix columns first.")
        _summary(results)
        return

    # 2. row count
    ok = len(submission) == len(expected)
    results.append(report("row count matches", ok, f"expected {len(expected)} rows, got {len(submission)}"))

    # 3. key column(s) match expected set (row-order agnostic)
    key_label = ", ".join(f"'{c}'" for c in key_columns)
    sub_keys = set(submission[key_columns].itertuples(index=False, name=None))
    exp_keys = set(expected[key_columns].itertuples(index=False, name=None))
    ok = sub_keys == exp_keys
    results.append(report(f"{key_label} values match expected set (row-order agnostic)", ok))

    # align for the remaining checks
    common_cols = sorted(exp_cols)
    sub_aligned = submission.sort_values(key_columns).reset_index(drop=True)[common_cols]
    exp_aligned = expected.sort_values(key_columns).reset_index(drop=True)[common_cols]

    # 4. dtypes
    dtype_mismatches = [
        c for c in common_cols
        if str(sub_aligned[c].dtype) != str(exp_aligned[c].dtype)
    ]
    ok = not dtype_mismatches
    detail = "; ".join(
        f"{c}: expected {exp_aligned[c].dtype}, got {sub_aligned[c].dtype}" for c in dtype_mismatches
    )
    results.append(report("dtypes match", ok, detail))

    # 5. values
    try:
        pd.testing.assert_frame_equal(sub_aligned, exp_aligned, check_dtype=False, check_like=False)
        ok = True
        detail = ""
    except AssertionError as e:
        ok = False
        detail = str(e).splitlines()[0]
    results.append(report("values match", ok, detail))

    _summary(results)


def _summary(results):
    n_pass = sum(results)
    print(f"\n{n_pass}/{len(results)} checks passed")


if __name__ == "__main__":
    main()
