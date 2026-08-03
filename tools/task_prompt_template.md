# Prompt template — generating a new task with an LLM

Copy this into your LLM chat (e.g. paste to Claude Code in this repo) after running
`tools/new_task.py` to scaffold the folder. Fill in the bracketed parts, or just describe what
you want in plain language and let the assistant pick reasonable specifics.

There are **two task styles** in this repo — pick one per task (see `tasks/003_.../task.md` vs.
`tasks/005_.../task.md` for reference examples of each):

- **`business_framed`** (most tasks so far): a sentence of business context, an open-ended
  deliverable list, graded by judgment. Closer to how the real interview *conversation* frames
  problems.
- **`exact_io_contract`** (e.g. task 005): terse, no business framing, a fixed input filename, a
  fixed output filename, lettered sub-steps, strict dtype requirements, and a real autograder via
  `tools/check_task.py`. This is closer to the real **platform's actual question format** —
  when in doubt, or when the user pastes you a real example question, match this style, not the
  business-framed one.

---

**Prompt to use:**

> Read `CURRICULUM.md` and `tasks/003_eda_customer_churn/` and `tasks/005_scores_dropna_collinear_column/`
> (as style references for the two task styles) in this repo.
>
> Write a new practice task for `tasks/<FOLDER>/`:
> - Topic: `[data_cleaning | data_querying | eda_visualization | ml_modeling | statistics]`
> - Subtopics to target (pick 2-4 precise bullets straight out of CURRICULUM.md): `[...]`
> - Difficulty: `[easy | medium | hard]`
> - Style: `[business_framed | exact_io_contract]`
> - Business framing (if `business_framed`): `[one sentence, or "you choose, keep it realistic for an applied/client-facing data science context"]`
>
> Requirements:
> 1. **`meta.yaml`** — fill in `subtopics`, `style`, set `status: ready`. If `exact_io_contract`,
>    also add a `check:` block (`enabled: true`, `output_file: <name>.csv`, `key_column: <id col>`)
>    — see task 005's `meta.yaml` for the exact shape. If no single column uniquely identifies a
>    row (e.g. output is "one row per streak/group"), use a comma-separated composite key, e.g.
>    `key_column: "store_id,start_date"` — see task 007's `meta.yaml`. If the task bundles several
>    small lettered parts (see the bundling guideline below), use a `checks:` list instead of a
>    single `check:` block — see task 008's `meta.yaml`.
> 2. **`task.md`** — for `business_framed`: business framing (1-3 sentences), dataset description,
>    and a numbered list of 3-6 precise, unambiguous deliverables (e.g. "return a dataframe
>    `result` with columns `[...]`", not vague prose). For `exact_io_contract`: skip the business
>    framing, state the exact input/output filenames, lettered sub-steps (a, b, c...), and any
>    dtype/format constraints explicitly — mirror task 005's phrasing style closely. Either way:
>    concrete, checkable, time-boxed (~10-25 min), no algorithmic trick questions.
> 3. **`data/generate_data.py`** — a standalone script using only pandas/numpy with a fixed
>    `np.random.seed(...)` that writes `data/<name>.csv` (or multiple CSVs if the task needs joins).
>    Data must be synthetic — no external downloads, no real personal data. Bake in the specific
>    data-quality issues the task is meant to test (missing values, dupes, mixed types, outliers,
>    class imbalance, etc.) deliberately, not randomly. Watch for dtype side effects worth testing
>    on purpose (e.g. NaN in an int column silently promotes it to float — task 005's whole point).
> 4. **`tasks/<FOLDER>/work.ipynb`** — starter notebook: markdown brief + a first code cell that
>    loads the data, then empty cells/headers scaffolding the deliverables (no solution code). If
>    `exact_io_contract`, mention `tools/check_task.py <id>` for self-checking in the brief.
> 5. **`solutions/<FOLDER>/solution.ipynb`** — a full worked solution: runnable top to bottom,
>    correct, with brief markdown commentary explaining *why* each step (not just what), and
>    where relevant a short note on an alternative valid approach. This is the file the learner
>    is not supposed to see until they run `tools/reveal_solution.py`. If `exact_io_contract`, the
>    last cell must write the output file to the **task** folder (not the solution folder) so it
>    can be copied into `solutions/<FOLDER>/expected/<output_file>` as the autograder's golden
>    reference — then delete the stray copy from the task folder afterward (the learner's folder
>    should start empty).
>
> After writing all files: run `python tools/build_index.py` to refresh the index; run
> `python data/generate_data.py` inside the task folder to confirm the generator works; for
> `exact_io_contract` tasks, execute the solution notebook once, move its output CSV into
> `solutions/<FOLDER>/expected/`, delete it from the task folder, then verify with
> `python tools/check_task.py <id>` after temporarily copying the expected file back as a
> submission (it should report all checks passing) — this proves the checker and solution agree
> before a learner ever sees the task.

---

## Guidelines the assistant should follow (paste-worthy, but also just good defaults)

- **Don't fragment tiny drills into many task folders.** If you're generating a set of small,
  closely related exercises (e.g. "one task per basic SQL clause"), bundle them into a **single**
  task with lettered parts (a, b, c...) in one `task.md`, one `work.ipynb`, one `solution.ipynb`
  — not N separate folders. Each folder in this repo carries real overhead (`meta.yaml`, its own
  `data/`, its own `solutions/.../expected/`); a task folder per single-line SQL query is not
  worth that overhead. Use a `meta.yaml` `checks:` list (see `tasks/008_.../meta.yaml`) instead
  of a single `check:` block — each entry gets its own `{name, output_file, key_column}`, and
  `tools/check_task.py <id>` grades every part in one run (`--part <name>` for just one). Reserve
  a dedicated folder for tasks substantial enough to warrant their own dataset/narrative/~15+ min
  of work.
- **Precision over cleverness.** The real test rewards fast, correct, boring solutions. Tasks
  here should be gradeable at a glance: exact column names, exact return types, exact rounding
  if it matters.
- **One task, one focus.** It's fine for a task to touch multiple curriculum topics (real
  problems do), but it should have a clear primary skill being drilled — check `meta.yaml`'s
  `topic` field matches what's actually being tested.
- **Synthetic, seeded, small.** Data should be generated by a script with a fixed seed, small
  enough to load and eyeball instantly (hundreds to low thousands of rows), and deliberately
  contain the specific issues the task is about.
- **No look-ahead in `work.ipynb`.** The starter notebook should not contain any solution code,
  not even a partial hint, beyond loading the data and restating the deliverables as headers.
- **`solution.ipynb` explains itself.** Assume the learner will read it *after* struggling with
  the problem — comments should teach, not just narrate.
- **Difficulty calibration:** easy = one clear technique, ~10-15 min. medium = 2-3 techniques
  combined, ~15-25 min. hard = multi-step pipeline or a genuinely tricky edge case, ~25-40 min —
  this roughly matches the real test's per-question time budget.
- **1:1 traceability between deliverables and solution — no undocumented work.** Every
  substantive step `solution.ipynb` performs must correspond to an explicit, numbered/lettered
  item in `task.md`'s deliverables list. If a solution needs to do something the learner wouldn't
  expect from reading the deliverables alone (e.g. detecting and correcting outliers, not just
  cleaning what's obviously listed), that step must be its own numbered deliverable, not folded
  invisibly into another one's code. Concretely: before finalizing a task, check that
  `solution.ipynb`'s section headers map one-to-one onto `task.md`'s deliverable numbers/letters,
  and grep the solution for any computation with no corresponding deliverable line. This repo's
  existing tasks follow this (verified: `tasks/001_.../task.md` deliverable #7 explicitly asks
  for the outlier-correction step its solution performs — nothing is done that isn't asked for
  anywhere in this repo's tasks as of this writing) — keep it that way for new tasks.
