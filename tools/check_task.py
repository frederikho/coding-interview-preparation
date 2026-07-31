#!/usr/bin/env python3
"""Self-grade a submission against a task's expected output, for tasks with an exact,
byte-for-byte-checkable I/O contract (meta.yaml has a `check:` block, or a `checks:` list for
multi-part tasks, with `enabled: true`).

Mirrors the platform's "partial scoring per step" — each check below is independent and reports
its own pass/fail, rather than one all-or-nothing diff.

    python tools/check_task.py 005
    python tools/check_task.py 008          # multi-part task: checks every part in one go
    python tools/check_task.py 008 --part b # just one part of a multi-part task
    python tools/check_task.py 005 --submission path/to/other.csv

Not every task has this — open-ended EDA/ML tasks are graded by judgment, not by matching one
correct output, and have no `check:`/`checks:` block.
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


def check_one(task_dir: Path, sol_dir: Path, output_file: str, key_columns: list, submission_path: Path) -> list:
    """Run the standard 5-check comparison for one output file. Returns a list of bools."""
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
        print("  (stopping further checks for this part — fix columns first)")
        return results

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

    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("task", help="Task id or folder name, e.g. '005' or '005_scores_...'")
    parser.add_argument("--submission", default=None, help="Path to your output CSV (single-check tasks only; default: from meta.yaml's check.output_file, inside the task folder)")
    parser.add_argument("--part", default=None, help="For multi-part tasks (meta.yaml has `checks:`): only run this part's name, e.g. 'b'")
    args = parser.parse_args()

    task_dir = find_folder(ROOT / "tasks", args.task)
    meta = yaml.safe_load((task_dir / "meta.yaml").read_text()) or {}
    sol_dir = ROOT / "solutions" / task_dir.name

    checks = meta.get("checks")
    single_check = meta.get("check")

    if checks:
        # Multi-part task: meta.yaml has `checks: [{name, output_file, key_column}, ...]`
        if args.submission:
            sys.exit("error: --submission isn't supported for multi-part tasks — each part reads its own output_file from the task folder")
        if args.part:
            checks = [c for c in checks if c["name"] == args.part]
            if not checks:
                sys.exit(f"error: no part named '{args.part}' in {task_dir.name}")

        all_results = []
        for c in checks:
            print(f"=== part {c['name']}: {c['output_file']} ===")
            key_columns = [k.strip() for k in str(c["key_column"]).split(",")]
            submission_path = task_dir / c["output_file"]
            results = check_one(task_dir, sol_dir, c["output_file"], key_columns, submission_path)
            all_results.extend(results)
            print(f"{sum(results)}/{len(results)} checks passed\n")
        _summary(all_results, label="checks")

    elif single_check and single_check.get("enabled"):
        output_file = single_check["output_file"]
        key_columns = [k.strip() for k in str(single_check["key_column"]).split(",")]
        submission_path = Path(args.submission) if args.submission else task_dir / output_file
        results = check_one(task_dir, sol_dir, output_file, key_columns, submission_path)
        _summary(results, label="checks")

    else:
        sys.exit(f"error: {task_dir.name} has no autograder — this task is graded by judgment, not exact match")


def _summary(results, label="checks"):
    n_pass = sum(results)
    print(f"{n_pass}/{len(results)} {label} passed")


if __name__ == "__main__":
    main()
