#!/usr/bin/env python3
"""Regression-check every autograded task in the repo: copy each task's own expected output(s)
into the task folder as a "submission", run tools/check_task.py against it, then clean up.

Used after any change that could affect multiple tasks (e.g. editing check_task.py itself).
Not part of the normal student workflow — that's check_task.py directly.

    python tools/verify_all.py
"""
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main():
    failures = []
    for task_dir in sorted((ROOT / "tasks").iterdir()):
        if not task_dir.is_dir() or task_dir.name.startswith("_"):
            continue
        meta_path = task_dir / "meta.yaml"
        if not meta_path.exists():
            continue
        meta = yaml.safe_load(meta_path.read_text()) or {}
        checks = meta.get("checks")
        single = meta.get("check")

        if checks:
            entries = checks
        elif single and single.get("enabled"):
            entries = [single]
        else:
            continue

        sol_dir = ROOT / "solutions" / task_dir.name
        copied = []
        for entry in entries:
            src = sol_dir / "expected" / entry["output_file"]
            dst = task_dir / entry["output_file"]
            if not src.exists():
                print(f"warning: {task_dir.name}: missing expected file {src}", file=sys.stderr)
                continue
            dst.write_bytes(src.read_bytes())
            copied.append(dst)

        task_id = meta.get("id")
        print(f"=== {task_dir.name} ===")
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "check_task.py"), str(task_id)],
            cwd=ROOT, capture_output=True, text=True,
        )
        print(result.stdout.strip())
        if result.returncode != 0 or "FAIL" in result.stdout:
            failures.append(task_dir.name)

        for dst in copied:
            dst.unlink()
        print()

    if failures:
        print(f"FAILED: {failures}")
        sys.exit(1)
    print("All autograded tasks passed.")


if __name__ == "__main__":
    main()
