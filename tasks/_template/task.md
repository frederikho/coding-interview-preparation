# Template — not a real task

This folder documents the expected shape of a task. Don't work it — use
`python tools/new_task.py --title "..." --topic ...` to create a real one, which scaffolds this
same layout under a numbered folder.

## Business framing

One to three sentences: who wants this analysis, why, what decision it feeds. Keeps every task
tied to a realistic "why," matching the consulting framing of the real assessment.

## Dataset

Name and describe every file under `data/`: columns, dtypes, size, and — importantly — how it
was generated (`data/generate_data.py`, seeded).

## Deliverables

1. Precise, numbered, checkable at a glance. Name exact variables/columns/return types.
2. ...
3. ...

## Notes

Gotchas or hints that don't give away the approach.
