# Explore an online course dataset and pitch the 3 most useful completion signals

> Variant of `tasks/003_.../` — same EDA skills (distributions, group comparisons, correlation,
> writing the takeaway), new story and dataset.

## Business framing

An online learning platform's product team wants a first pass before committing to a
"completion nudges" feature: what does the data actually show about who finishes a course, and
which 2-3 factors look most worth acting on?

## Dataset

`data/course_activity.csv` (generate with `python data/generate_data.py`, seed=456), 1800 rows:

| column | description |
|---|---|
| `student_id` | unique id |
| `enrollment_type` | `Self-paced` / `Cohort` / `Bootcamp` |
| `weeks_enrolled` | weeks since enrollment |
| `num_videos_watched` | count of lecture videos watched |
| `quiz_score_avg` | average quiz score (0-100) |
| `forum_posts` | number of discussion-forum posts made |
| `completed` | 1 if the student completed the course, 0 otherwise (target) |

## Deliverables

Work in `work.ipynb`. This is an EDA task — every plot/table should end in a one-sentence
takeaway written in markdown, not just code output.

1. **First look.** `.info()`, `.describe()`, completion rate overall, and missingness check
   (there shouldn't be any — confirm it).
2. **Univariate distributions.** Plot `weeks_enrolled` and `quiz_score_avg` distributions
   (histogram or KDE). Are they skewed? Any values that look like they need attention?
3. **Completion rate by category.** For `enrollment_type`: compute completion rate per category
   (`groupby(...)['completed'].mean()`) and visualize it (bar chart). Which category stands out?
4. **Completion vs. numeric features.** For `num_videos_watched` and `forum_posts`: compare
   their distributions between completers and non-completers (grouped boxplot or overlaid KDE
   per `completed` value). Describe the direction of the relationship in one sentence each.
5. **Correlation check.** Produce a correlation heatmap of the numeric columns (including
   `completed`). Note any surprisingly weak or strong relationships.
6. **The pitch.** In a final markdown cell, name the **3 features you'd tell the product team to
   focus on**, ranked, each with a one-sentence justification pointing back to a specific plot or
   number above.

## Notes

- Don't just produce plots — the grading signal here (and in the real test) is the
  interpretation sentence attached to each one.
- Prefer bar charts over pie charts for the categorical breakdown.
