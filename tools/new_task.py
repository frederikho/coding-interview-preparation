#!/usr/bin/env python3
"""Scaffold a new task folder + matching hidden-solution folder.

This only creates the skeleton (folders, meta.yaml, a starter task.md, empty work.ipynb and
solution.ipynb). It does NOT write the actual problem or solution content — that's the LLM's
job, guided by tools/task_prompt_template.md. Typical flow:

    python tools/new_task.py --title "Window functions on sales data" --topic data_querying \
        --difficulty medium

    # then, in your LLM chat (e.g. this Claude Code session):
    "Read tools/task_prompt_template.md and CURRICULUM.md, then fill in
     tasks/005_window_functions_on_sales_data/task.md and
     solutions/005_window_functions_on_sales_data/solution.ipynb, plus a data generator."

    python tools/build_index.py
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nbutil import write_notebook, md, code  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TOPICS = {"data_cleaning", "data_querying", "eda_visualization", "ml_modeling", "statistics"}


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
    return re.sub(r"_+", "_", slug)


def next_id() -> int:
    existing = [p.name for p in (ROOT / "tasks").iterdir() if p.is_dir() and not p.name.startswith("_")]
    nums = [int(n.split("_")[0]) for n in existing if n.split("_")[0].isdigit()]
    return max(nums, default=0) + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--title", required=True, help="Short human-readable task title")
    parser.add_argument("--topic", required=True, choices=sorted(TOPICS))
    parser.add_argument("--difficulty", default="medium", choices=["easy", "medium", "hard"])
    parser.add_argument("--minutes", type=int, default=20, help="Estimated time to complete")
    parser.add_argument("--id", type=int, default=None, help="Override auto-incremented id")
    args = parser.parse_args()

    task_id = args.id or next_id()
    folder_name = f"{task_id:03d}_{slugify(args.title)}"
    task_dir = ROOT / "tasks" / folder_name
    sol_dir = ROOT / "solutions" / folder_name

    if task_dir.exists():
        sys.exit(f"error: {task_dir} already exists")

    (task_dir / "data").mkdir(parents=True)
    sol_dir.mkdir(parents=True)

    meta = f"""id: {task_id}
title: "{args.title}"
topic: {args.topic}         # primary topic: data_cleaning | data_querying | eda_visualization | ml_modeling | statistics
subtopics: []                # e.g. [missing_values, outliers] — see CURRICULUM.md section headers
difficulty: {args.difficulty}       # easy | medium | hard
estimated_minutes: {args.minutes}
status: draft                # draft | ready | in_progress | done
tags: []
"""
    (task_dir / "meta.yaml").write_text(meta)

    task_md = f"""# {args.title}

> STATUS: draft — this task was scaffolded but not yet written.
> Fill in via `tools/task_prompt_template.md`, then set `status: ready` in `meta.yaml`
> and run `python tools/build_index.py`.

## Business framing

_(1-3 sentences: who wants this, why, what decision it feeds.)_

## Dataset

_(Describe the table(s) in `data/`. Name, columns, dtypes, size, how it was generated.)_

## Deliverables

1. _(precise, numbered, unambiguous — mirror the style of the real test)_
2. ...

## Notes

_(Any gotchas, edge cases, or hints worth flagging without giving away the approach.)_
"""
    (task_dir / "task.md").write_text(task_md)

    write_notebook(
        str(task_dir / "work.ipynb"),
        [
            md(f"# {args.title}\n\nRead `task.md` in this folder for the full brief.\nWork the problem below."),
            code("import pandas as pd\nimport numpy as np\n"),
            code("df = pd.read_csv('data/data.csv')\ndf.head()"),
            md("## Your solution"),
            code(""),
        ],
    )

    write_notebook(
        str(sol_dir / "solution.ipynb"),
        [
            md(f"# Solution — {args.title}\n\nOne worked approach. Not the only correct one — "
               "compare *reasoning*, not just final code, against your own attempt."),
            code("import pandas as pd\nimport numpy as np\n"),
            code(""),
        ],
    )

    (task_dir / "data" / "README.md").write_text(
        "Put a `data.csv` (or a `generate_data.py` that creates one) here.\n"
        "Prefer synthetic, programmatically generated data so the task has no external "
        "download dependency and is reproducible with a fixed random seed.\n"
    )

    print(f"Created {task_dir.relative_to(ROOT)}")
    print(f"Created {sol_dir.relative_to(ROOT)}")
    print("Next: write task.md + a data generator + solution.ipynb (see tools/task_prompt_template.md),")
    print("then run: python tools/build_index.py")


if __name__ == "__main__":
    main()
