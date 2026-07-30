# Curriculum — BCG X Forward Deployed AI Scientist (Internship) Coding Test

Grounded in public reports of the BCG / BCG X CodeSignal / Data Science Fundamentals (DSF)
assessment (2024–2026 candidate write-ups). Treat the specifics as "best available intel," not
an official spec — the point is to be fluent enough with the underlying operations that the exact
platform or question wording doesn't matter.

## What the test actually looks like

- **Format:** proctored online assessment, 90–120 minutes, via CodeSignal (sometimes HackerRank).
  Python (and sometimes R) allowed. Allowed libraries: pandas, numpy, scikit-learn (stdlib + docs
  allowed; no internet search for answers, no AI tools during the real test).
- **Sections observed across multiple candidate reports (details vary run to run):**
  1. **Multiple choice, ~9–15 questions, ~20 min**, itself split into sub-areas:
     - Probability & statistics (~2 questions) — includes conditional probability / Bayes'
       theorem-style problems. Read carefully; these are more about correctly identifying what's
       being asked than about heavy computation.
     - Machine learning fundamentals (~5–6 questions) — bias-variance tradeoff, overfitting/
       underfitting, model evaluation metrics. Straightforward if the concepts are solid — don't
       overthink, move fast to protect time for the coding section.
  2. **SQL practice** — 1–2 substantial query questions (joins, filtering, aggregation, window
     functions, subqueries), ~35 min in some reports.
  3. **Practical coding, 3–4 problems, in a Jupyter-like environment** — data cleaning/
     preprocessing, EDA, feature engineering, model building & evaluation. Per one detailed
     report: the coding problems are **thematically related but technically independent** — each
     is self-contained (you don't need problem 1's answer to attempt problem 2), and you can skip
     around. Not LeetCode-style algorithms; more like consecutive-but-decoupled steps of a Kaggle
     workflow.
- **What's graded:** speed and functional correctness over elegance. Reports suggest ~60–70%
  correctness was enough to pass — this is a screen for "can you do the job fast," not a
  perfection test.
- **House style (coding questions):** read like a condensed real project — a business framing
  sentence, a dataset description, then 3–6 concrete deliverables ("compute X", "return a
  dataframe with columns Y", "which segment has the highest Z") — **or**, per direct examples
  seen, a terser variant with no framing at all: fixed input/output filenames, lettered
  sub-steps, strict dtype requirements, explicit per-step partial scoring.

This repo covers both coding-question styles (see `tasks/003_.../task.md` for business-framed,
`tasks/005_.../task.md` for the terse exact-I/O-contract variant — prefer the latter when
writing new tasks, it's the closer match to confirmed real examples), plus an MCQ quiz
(`quiz/quiz.html`) for the concept-check section, and dedicated statistics coverage (§5) for the
probability/stats sub-area.

## How to use this document

Each topic below lists the **precise operations** you should be able to produce from memory,
fast, without looking up syntax. Use it two ways:
1. As a checklist — work through `tasks/` until every bullet here feels automatic.
2. As a spec for generating new tasks — when you (or an LLM) writes a new task, it should target
   one or more bullets explicitly (recorded in the task's `meta.yaml` under `subtopics`).

---

## 1. Data Cleaning & Preprocessing

**Loading & shaping**
- Read CSV/Excel/JSON/Parquet with `pd.read_*`; handle bad delimiters, encoding issues
  (`encoding=`), inconsistent headers (`skiprows`, `names=`), and mixed dtypes on load
  (`dtype=`, `low_memory=False`).
- Reshape: `melt`, `pivot`/`pivot_table`, `stack`/`unstack`, `explode` (list-valued columns).
- Set/reset index, `MultiIndex` creation and slicing with `.loc`.

**Missing data**
- Detect: `isna().sum()`, `isna().mean()` (percent missing per column), missingness heatmaps.
- Handle: drop (`dropna` with `subset`/`thresh`), fill with constant/mean/median/mode
  (`fillna`), forward/back fill for time series (`ffill`/`bfill`), group-wise imputation
  (`groupby(...).transform(lambda s: s.fillna(s.median()))`), `sklearn.impute.SimpleImputer`
  and `KNNImputer`.
- Know when each strategy is appropriate (MCAR vs. systematic missingness; leakage risk of
  imputing before train/test split).

**Duplicates & consistency**
- `duplicated()`, `drop_duplicates(subset=, keep=)`.
- Fix inconsistent categorical labels (`"NY"` vs `"New York"` vs `"ny"`): `.str.strip()`,
  `.str.lower()`, mapping dicts, `replace()`, fuzzy matching when needed.
- Whitespace/casing normalization across string columns in one pass.

**Type conversion & parsing**
- `astype`, `pd.to_numeric(errors="coerce")`, `pd.to_datetime(errors="coerce")`.
- Extract structured info from strings: regex with `.str.extract`, `.str.split`, splitting a
  combined "City, State" column into two.
- Convert currency/percent strings (`"$1,200.50"`, `"15%"`) into numeric columns.
- **Dtype-preservation trap:** any `NaN` in a nominally-integer column silently promotes it to
  `float64` on load (pandas' legacy dtype system has no integer `NaN`). If a spec requires the
  column stay `int` after cleaning, dropping/filling the `NaN`s isn't enough — you also need an
  explicit `.astype(int)` afterward. Graders that check dtypes exactly (see `tasks/005_.../`)
  will fail a technically-correct-looking `float64` column that should be `int64`.
- **Timezones and datetime formatting** (a named prep-guide topic, not yet drilled by a task
  here):
  - Naive vs. timezone-aware timestamps: `pd.to_datetime(col)` produces naive timestamps by
    default; `.dt.tz_localize("UTC")` attaches a timezone to naive data (declares what it already
    is), `.dt.tz_convert("America/New_York")` converts an already-aware timestamp to a different
    zone (changes the clock value). Calling `tz_convert` on naive data raises — that mix-up is
    the most common bug here.
  - Comparing or subtracting a naive and an aware timestamp raises `TypeError` — a frequent
    silent trap when merging two datetime columns from different sources (e.g. one CSV logged
    in UTC, another already localized).
  - Mixed-format datetime strings on load: `pd.to_datetime(col, format="mixed")` (pandas ≥ 2.0)
    infers per-row instead of failing on the first inconsistent format — see `tasks/001_.../`
    for a worked example (dates only, not timezones).
  - Formatting back out: `.dt.strftime("%Y-%m-%d")` for a fixed display/export format — relevant
    any time a spec requires an exact string format in an output CSV (see `tasks/007_.../` for a
    worked date-formatting-on-export example, again without timezones).

**Outliers**
- Detect via IQR rule, z-score, percentile clipping, boxplots.
- Treat: clip (`.clip(lower, upper)`), remove, or winsorize; justify the choice given context
  (fraud detection vs. sensor noise vs. genuine rare events you shouldn't touch).

**Feature engineering basics**
- Binning/discretizing continuous variables (`pd.cut`, `pd.qcut`).
- Date features: extract year/month/day-of-week/is_weekend from a datetime column; compute
  durations between two datetime columns.
- Encode categoricals: one-hot (`pd.get_dummies`, `OneHotEncoder`), ordinal/label encoding,
  target/frequency encoding, and knowing which fits which model family.
- Scale/normalize: `StandardScaler`, `MinMaxScaler`, `RobustScaler` — and *why* you'd fit the
  scaler on train only.

**Deliverable shapes to expect:** "return a cleaned dataframe with these exact dtypes", "how many
rows had missing X and what did you do about it", "write a function `clean(df) -> df`".

---

## 2. Data Querying & Data Retrieval

**Pandas as a query engine**
- Boolean filtering, `.query()`, multi-condition filters (`&`, `|`, parentheses!), `.isin()`,
  `.between()`.
- `groupby` fluency: single/multiple keys, multiple aggregations (`.agg({"a": "sum", "b":
  ["mean", "count"]})`), named aggregation (`pd.NamedAgg`), `.transform()` vs `.apply()` vs
  `.agg()` — know exactly when each is needed (row-aligned result vs. reduced result vs.
  arbitrary function).
- Sorting, `nlargest`/`nsmallest`, ranking (`.rank()`), window-style ops (`rolling`, `expanding`,
  `shift`, `diff`, `cumsum`, `pct_change`) for time series.
- Merges: all join types (`inner`/`left`/`right`/`outer`), merging on multiple keys, merging on
  index, `validate=` to catch cardinality bugs, `indicator=True` to debug a join,
  `concat` (rows vs. columns, `keys=` for hierarchical results).
- `crosstab` and `pivot_table` for summary tables with margins.

**SQL** (this is a scored section on its own — do not neglect it)
- `SELECT` with `WHERE`, `GROUP BY`/`HAVING`, `ORDER BY`, `LIMIT`.
- All join types, self-joins, multi-table joins (3+ tables).
- Aggregates: `COUNT`, `COUNT(DISTINCT ...)`, `SUM`, `AVG`, `MIN`/`MAX`.
- Subqueries (scalar, correlated, in `WHERE`/`FROM`), CTEs (`WITH ... AS`).
- Window functions: `ROW_NUMBER()`, `RANK()`/`DENSE_RANK()`, `LAG`/`LEAD`,
  running totals with `SUM(...) OVER (PARTITION BY ... ORDER BY ...)`.
- `CASE WHEN` for conditional aggregation ("pivot" without PIVOT).
- Date functions (`DATE_TRUNC`, `EXTRACT`, date arithmetic) — dialect-agnostic idea, exact
  syntax varies; know the Postgres/DuckDB flavor since that's closest to what a browser-based
  test environment tends to use.
- Classic interview patterns: top-N per group, running/cumulative totals, month-over-month
  change, find duplicates, gaps-and-islands, "customers who bought A but not B".
- **Gaps-and-islands** (find runs of consecutive rows meeting a condition, e.g. "5+ consecutive
  days where sales beat the yearly average") — the standard technique: take
  `ROW_NUMBER() OVER (PARTITION BY <group> ORDER BY <date>)` minus
  `ROW_NUMBER() OVER (PARTITION BY <group>, <flag> ORDER BY <date>)`. This difference is constant
  within each unbroken run and changes at every break, so `GROUP BY <group>, <that difference>`
  isolates each run ("island"). Worked example: `tasks/007_.../`.
- **Date-bucketed conditional counting** — e.g. "per quarter in 2023, count clients where budget
  > $1M and project duration > 3 months": combine `DATE_TRUNC('quarter', date_col)` (or
  `EXTRACT(quarter FROM date_col)`), a computed duration (`end_date - start_date`, or
  `DATE_DIFF('month', start_date, end_date)`), a `WHERE` on both thresholds, and `GROUP BY` the
  quarter bucket. Not yet a dedicated task in this repo as of this writing — a good next one to
  generate via `tools/new_task.py` + the prompt template.

**In this repo:** SQL tasks run against pandas dataframes via **DuckDB** (`duckdb.sql(...)`),
so you write real SQL against real data without standing up a database server.

**Deliverable shapes to expect:** "write a SQL query that returns...", "using groupby, produce a
dataframe with one row per customer showing...", "find the top 3 products per region by revenue".

---

## 3. Exploratory Data Analysis & Visualization

**Descriptive statistics**
- `.describe()`, `.value_counts(normalize=True)`, skewness/kurtosis, correlation matrices
  (`.corr()`), covariance.
- Group-wise summary stats and comparing distributions across groups.

**Distributions & relationships**
- Univariate: histograms, KDE plots, boxplots, violin plots — and reading them (skew, modality,
  spread, outliers).
- Bivariate: scatter plots (with regression line / `sns.regplot`), pair plots
  (`sns.pairplot`), correlation heatmaps (`sns.heatmap`).
- Categorical vs. numeric: grouped boxplots/bar charts, `sns.catplot`.
- Time series: line plots, resampling before plotting (`df.resample("M").mean()`), rolling
  averages overlaid on raw data.

**Visualization craft**
- matplotlib fundamentals: figure/axes objects (not just `plt.plot`), subplots grid,
  titles/labels/legends, `figsize`, saving figures.
- seaborn fundamentals: the `hue`/`col`/`row` faceting pattern, choosing the right plot type
  for the question being asked (this is often what's actually graded — not the code, the choice).
- Know the "which chart for which question" table cold:
  - distribution of one variable → histogram/KDE
  - compare distributions across groups → boxplot/violin
  - relationship between two continuous vars → scatter (+ trendline)
  - relationship between two categoricals → stacked/grouped bar, crosstab heatmap
  - change over time → line chart
  - part-to-whole → stacked bar (avoid pie charts in a professional context)

**Turning EDA into insight**
- Every plot/table should end in a one-sentence business takeaway. Practice writing that
  sentence — this is very likely what's graded in free-text/markdown answer cells, and it's the
  single most consulting-flavored skill in the whole test.
- Spotting and calling out data quality issues discovered *during* EDA (leakage hints, class
  imbalance, suspicious constant columns, near-duplicate features).

**Deliverable shapes to expect:** "produce a chart showing X and describe what it tells us",
"identify and justify which 3 features look most predictive of Y", "summarize the key patterns
in this dataset in bullet points".

---

## 4. Machine Learning & Predictive Modeling

**Problem framing**
- Classification vs. regression vs. clustering — recognize which from the business question.
- Baseline first: majority-class / mean-prediction baseline before any model, to contextualize
  later metrics.

**Train/test discipline**
- `train_test_split` (with `stratify=` for classification), the golden rule of fitting
  transformers (`Scaler`, `Imputer`, `OneHotEncoder`, target encoders) on train only and
  applying to test — recite *why* leakage happens without this.
- `sklearn.pipeline.Pipeline` and `ColumnTransformer` to bundle preprocessing + model into one
  fit/predict-safe object — expect to be asked to build one from scratch under time pressure.
- Cross-validation: `KFold`, `StratifiedKFold`, `cross_val_score`, `cross_validate` for multiple
  metrics at once.

**Models to have ready, with a 1-line "when to use" for each**
- Linear/Logistic Regression — interpretable baseline, linear relationships.
- Decision Tree — interpretable, captures non-linearity, prone to overfit.
- Random Forest / Gradient Boosting (`GradientBoostingClassifier`, or `xgboost`/`lightgbm` if
  available) — strong tabular baseline, handles non-linearity and interactions well.
- KMeans — unsupervised segmentation when there's no label.
- KNN, Naive Bayes — know they exist and their assumptions, lower priority to hand-code fast.

**Evaluation**
- Classification: accuracy, precision, recall, F1, ROC-AUC, confusion matrix
  (`classification_report`, `confusion_matrix`, `roc_curve`/`roc_auc_score`) — and crucially,
  *which metric matters when classes are imbalanced* (accuracy is a trap).
- **Log loss (binary cross-entropy)** — unlike accuracy/F1, it scores the model's *predicted
  probabilities*, not just the final class label: it heavily penalizes confident-and-wrong
  predictions (predicting 0.99 for a case that turns out negative costs far more than predicting
  0.6). Prefer it over accuracy when you care about well-calibrated probabilities, not just the
  argmax decision — `sklearn.metrics.log_loss`.
- Regression: MAE, MSE, RMSE, R² — and when to prefer MAE (outlier-robust) over RMSE.
- Reading a confusion matrix out loud: false positive vs. false negative cost in a business
  framing (e.g. churn: missing a churner vs. wasting a retention offer).

**Model interpretation & iteration**
- Feature importance (`.feature_importances_`, coefficients, permutation importance).
- Basic hyperparameter tuning: `GridSearchCV`/`RandomizedSearchCV`, and knowing which 2–3
  hyperparameters matter most per model family (e.g. `max_depth`/`n_estimators` for
  tree ensembles, `C` for logistic regression).
- Diagnosing over/underfitting from train vs. test score gap; learning curves conceptually.

**Bias-variance tradeoff — the classic MCQ framing, worth reciting cold:**
- High bias (underfitting): model too simple, poor train *and* test performance. Fix: more
  features, less regularization, a more flexible model family.
- High variance (overfitting): model too flexible, great train performance, poor test
  performance — the model memorized noise. Fix: more data, more regularization, simpler model,
  fewer features, early stopping, ensembling (e.g. bagging/random forests reduce variance).
- Know which knob moves which way for each model family: `max_depth` ↑ → variance ↑ (trees);
  regularization strength (`C` in `LogisticRegression`, `alpha` in `Ridge`/`Lasso`) ↑ → bias ↑,
  variance ↓; `n_estimators` in random forest → mostly reduces variance, doesn't add bias;
  `n_estimators`/learning rate in gradient boosting → more of *both* if unchecked (boosting fits
  residuals, so it can overfit with too many rounds unlike bagging).
- k-fold cross-validation exists specifically to get a variance-robust estimate of test
  performance from limited data — know why a single train/test split can be misleading on a
  small dataset.

**Ensemble learning — bagging vs. boosting, its own recurring MCQ topic:**
- **Bagging** (bootstrap aggregating — random forest is the canonical example): train many
  models *independently and in parallel*, each on a bootstrap-resampled subset of the data (and
  often a random feature subset too), then average/vote. Primarily reduces **variance**; doesn't
  really change bias relative to a single deep tree. Parallelizable, and generally hard to
  overfit by adding more trees.
- **Boosting** (gradient boosting, AdaBoost, XGBoost/LightGBM): train models *sequentially*,
  each new one focused on correcting the previous ensemble's errors (fitting residuals /
  reweighting misclassified points). Reduces both bias and variance versus a single weak
  learner, but *can* overfit if run for too many rounds or with too high a learning rate — unlike
  bagging, more boosting rounds isn't a free lunch. Not parallelizable across rounds (each round
  depends on the last).
- One-line disambiguator if asked cold: "bagging averages independent models to fight variance;
  boosting chains models to fight bias, at some variance risk if over-tuned."

**Deliverable shapes to expect:** "build a pipeline that predicts churn and report precision/
recall", "which 3 features drive the model most and does that make business sense", "compare
two models and recommend one, justifying the metric you used to decide". For the MCQ section:
"which of the following would most likely reduce overfitting", "a model has high train accuracy
and low test accuracy — this is an example of...".

---

## 5. Probability & Statistics / Experimental Design

This is its own scored MCQ sub-section on the real test (~2 probability questions among the
concept MCQs) plus shows up as a coding-task skill ("basic statistical calculations"). Unlike
§§1–4, drilling here is split between the MCQ quiz (`quiz/quiz.html`) for concept recall and one
coding task (`tasks/006_.../`) for the hands-on computation.

**Probability**
- Conditional probability, independence, the multiplication and addition rules.
- **Bayes' theorem** — be able to set one up from a word problem under time pressure:
  `P(A|B) = P(B|A) * P(A) / P(B)`, and the classic trap (base-rate neglect: a test being "95%
  accurate" does not mean a positive result is 95% likely to be a true positive — it depends on
  the prior/base rate).
- Expected value, variance of a random variable; know the normal, binomial, and Poisson
  distributions well enough to recognize which fits a given scenario (e.g. "number of support
  calls per day" → Poisson; "pass/fail per trial" → binomial).
- **Combinatorics / counting problems** — per direct candidate reports, expect at least one
  "card-drawing" or urn-style word problem (e.g. "probability of drawing 2 aces from a shuffled
  deck in 3 draws without replacement"). These are long on reading, short on math once set up
  correctly:
  - Permutations (`n! / (n-k)!`, order matters) vs. combinations (`n! / (k!(n-k)!)`, order
    doesn't) — the first decision to make in any such problem is which one applies.
  - With replacement (independent draws, probabilities stay constant) vs. without replacement
    (draws are dependent, the denominator shrinks each time — this is where hypergeometric-style
    reasoning applies, even without needing to name the distribution).
  - Slow down on reading comprehension before computing — misidentifying what's being asked
    (e.g. "at least one" vs. "exactly one") is the more common failure mode than the arithmetic
    itself. "At least one" is almost always easier via the complement: `1 - P(none)`.

**Descriptive vs. inferential statistics**
- Population vs. sample; sample mean/variance as *estimators* of population parameters (why
  sample variance divides by `n-1`, not `n` — Bessel's correction, at least at a conceptual
  level).
- Standard deviation vs. standard error of the mean — a very common confusion to be fast at
  disambiguating (SEM = SD / √n; SEM shrinks as sample size grows, SD doesn't).

**Hypothesis testing**
- Null vs. alternative hypothesis, one-tailed vs. two-tailed tests.
- p-value: the probability of seeing data this extreme *if the null hypothesis were true* — not
  "the probability the null hypothesis is true" (a very common MCQ trap).
- Significance level (α, typically 0.05), Type I error (false positive — rejecting a true null)
  vs. Type II error (false negative — failing to reject a false null), and the tradeoff between
  them (lowering α reduces Type I errors but increases Type II errors, all else equal).
- Confidence intervals: a 95% CI means "if we repeated this sampling process many times, 95% of
  the resulting intervals would contain the true parameter" — not "95% probability the true
  value is in this specific interval." Know how to compute one for a mean (`scipy.stats` or by
  hand: `x̄ ± z*(σ/√n)` or `t*(s/√n)` for small samples).
- Common tests and when to use each: one-sample / two-sample t-test (compare means), paired
  t-test (before/after on the same subjects), chi-square test (categorical association),
  ANOVA (compare means across 3+ groups). `scipy.stats.ttest_ind`, `ttest_rel`,
  `chi2_contingency`, `f_oneway`.

**Regression assumptions** (relevant when a linear/logistic model is on the table)
- Linearity, independence of errors, homoscedasticity (constant error variance), normality of
  residuals, no severe multicollinearity (check with a correlation matrix or VIF). Know what
  breaking each assumption does to inference (not necessarily to prediction accuracy).

**A/B testing / experimental design** — this is where stats meets the FDE business context
directly, and a very likely coding-task framing ("did this change actually improve the metric,
or is it noise?"):
- Randomization, control vs. treatment group, avoiding selection bias.
- Picking a metric and a minimum detectable effect *before* running the test.
- Running the test: compute group means/proportions, run the appropriate test (t-test for
  continuous metrics, proportions z-test / chi-square for conversion-rate-style metrics),
  report the p-value and a confidence interval on the *effect size* (not just "significant or
  not").
- Common pitfalls to name if asked: peeking at results early and stopping as soon as p < 0.05
  (inflates false-positive rate), multiple comparisons without correction (running many metrics
  and reporting whichever came out significant), novelty effects, sample ratio mismatch.

**Deliverable shapes to expect:** MCQs testing whether you can correctly interpret a p-value/CI,
identify Type I vs. II error, or apply Bayes' theorem to a short scenario; coding tasks asking
you to run a t-test between two groups and state whether the difference is statistically
significant, with a business-framed conclusion.

---

## Cross-cutting: speed habits worth drilling

Because the real test rewards speed over polish, practice these until they're reflexive:
- Writing a `groupby().agg()` one-liner without checking docs.
- Writing an inner/left join with `validate=` without checking docs.
- Building a `ColumnTransformer` + `Pipeline` skeleton from a blank cell in under 3 minutes.
- Going from "here's a dataframe" to "here's a `.describe()`, `.info()`, missingness %, and one
  relevant plot" in under 2 minutes, as a default first move on any new dataset.
- Writing the SQL equivalent of any pandas groupby/join you just wrote, and vice versa.

## Topic tags used in `meta.yaml`

`data_cleaning`, `data_querying`, `eda_visualization`, `ml_modeling`, `statistics` — a task may
span more than one topic (most realistic ones do); list the primary topic first. MCQ quiz
questions use this repo's separate topic vocabulary — see `quiz/README.md`.
