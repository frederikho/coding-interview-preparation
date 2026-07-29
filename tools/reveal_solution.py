#!/usr/bin/env python3
"""Reveal a task's hidden solution by copying it into the task folder.

Solutions live in solutions/<task_folder>/solution.ipynb, outside tasks/, so they don't stare
at you while you work. Run this only once you've actually attempted the task:

    python tools/reveal_solution.py 003
    # -> creates tasks/003_.../solution_revealed.ipynb

Then open both notebooks side by side in Jupyter Lab, or use tools/run_notebook.py to execute
both headlessly and diff the outputs.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find_folder(base: Path, task_ref: str) -> Path:
    task_ref = str(task_ref)
    matches = [d for d in base.iterdir() if d.is_dir() and (d.name == task_ref or d.name.split("_")[0] == task_ref.zfill(3))]
    if not matches:
        sys.exit(f"error: no task matching '{task_ref}' under {base}")
    if len(matches) > 1:
        sys.exit(f"error: ambiguous match for '{task_ref}': {[m.name for m in matches]}")
    return matches[0]


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python tools/reveal_solution.py <task_id_or_folder>")
    task_ref = sys.argv[1]

    task_dir = find_folder(ROOT / "tasks", task_ref)
    sol_dir = ROOT / "solutions" / task_dir.name
    sol_nb = sol_dir / "solution.ipynb"
    if not sol_nb.exists():
        sys.exit(f"error: {sol_nb} does not exist yet")

    dest = task_dir / "solution_revealed.ipynb"
    if dest.exists():
        print(f"Already revealed at {dest.relative_to(ROOT)}")
        return

    shutil.copy(sol_nb, dest)
    print(f"Revealed -> {dest.relative_to(ROOT)}")
    print("Open it in Jupyter Lab next to work.ipynb, or run:")
    print(f"  python tools/run_notebook.py {task_dir.relative_to(ROOT)}/work.ipynb")
    print(f"  python tools/run_notebook.py {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
