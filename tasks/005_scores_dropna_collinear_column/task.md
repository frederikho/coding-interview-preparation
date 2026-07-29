# Scores dataset: drop NaN rows and a collinear column

> **Style note:** unlike most tasks in this repo, this one is written in the terse,
> exact-I/O-contract style of the real platform questions — precise input/output filenames,
> lettered sub-steps, strict dtype requirements, and no business framing. Practice both styles;
> the real test is closer to this one, but the reasoning skills are the same ones drilled
> elsewhere in this repo.

## Requirements

In this question, you are given a dataset. Your task is to perform some simple data
preprocessing.

The dataset contains the results from three math tests and a final exam for a group of
students. Columns of the dataset are:

- `student_id` (type: int) — unique student identifier
- `test_1` (type: int) — student's result in the first test
- `test_2` (type: int) — student's result in the second test
- `test_3` (type: int) — student's result in the third test
- `exam_mark` (type: int, one of the following: 5, 4, 3, 2) — student's result in the final exam

The dataset is located in the `data/scores.csv` file.

Perform the following data preparation steps using any of the Python packages, including
pandas, numpy, and scikit-learn:

**a.** Some results from `test_3` were not recorded correctly and contain `NaN` values. Drop
all the rows that contain `NaN` values.

**b.** The results from `test_2` are nearly linearly dependent on `test_1` results. To exclude
the dependency effect, drop the `test_2` column from the dataset.

## Notes

- Tests are designed to be column- and row-order agnostic, meaning you may change the order of
  the columns or rows in the dataset in any way you find helpful.
- The datatypes of the columns should remain unchanged for tests to pass. Note that a column
  with datatype `float` is considered different from a column with datatype `int`, even in case
  the values are the same. (Hint: what dtype does `test_3` load as, given it contains `NaN`?
  What do you need to do after dropping the `NaN` rows to make it match the declared `int` type
  from the spec above?)

After conducting all the steps, save the processed dataset as a CSV file named
`processed_scores.csv` in this task folder (next to `work.ipynb`).

This question supports partial scoring — each step is checked separately. Self-check with:

```bash
python tools/check_task.py 005
```
