# Curriculum — BCG X Forward Deployed AI Scientist (Internship) Coding Test

Grounded in public reports of the BCG / BCG X CodeSignal / Data Science Fundamentals (DSF)
assessment (2024–2026 candidate write-ups). Treat the specifics as "best available intel," not
an official spec — the point is to be fluent enough with the underlying operations that the exact
platform or question wording doesn't matter.

## What the test actually looks like

- **Format:** proctored online assessment, 90–120 minutes, via CodeSignal (sometimes HackerRank).
  Python only. Allowed libraries: pandas, numpy, scikit-learn (stdlib + docs allowed; no internet
  search for answers, no AI tools during the real test).
- **Sections observed across reports:**
  1. Statistics / ML fundamentals — ~15 multiple-choice questions, ~20 min.
  2. SQL practice — 1–2 substantial query questions, ~35 min.
  3. Programming questions — 3–4 coding challenges, mostly pandas + a scikit-learn task, framed as
     realistic mini data-science-project steps (clean → query/aggregate → explore/visualize →
     model), not LeetCode-style algorithms.
- **What's graded:** speed and functional correctness over elegance. Reports suggest ~60–70%
  correctness was enough to pass — this is a screen for "can you do the job fast," not a
  perfection test.
- **House style:** questions read like a condensed real project — a business framing sentence,
  a dataset description, then 3–6 concrete deliverables ("compute X", "return a dataframe with
  columns Y", "which segment has the highest Z").

This repo's tasks are written in that style: a short business framing, a dataset, and a numbered
list of precise deliverables — deliberately more explicit than a real interview question, since
the goal here is to drill the underlying operations to fluency, not to practice ambiguity.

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
- Regression: MAE, MSE, RMSE, R² — and when to prefer MAE (outlier-robust) over RMSE.
- Reading a confusion matrix out loud: false positive vs. false negative cost in a business
  framing (e.g. churn: missing a churner vs. wasting a retention offer).

**Model interpretation & iteration**
- Feature importance (`.feature_importances_`, coefficients, permutation importance).
- Basic hyperparameter tuning: `GridSearchCV`/`RandomizedSearchCV`, and knowing which 2–3
  hyperparameters matter most per model family (e.g. `max_depth`/`n_estimators` for
  tree ensembles, `C` for logistic regression).
- Diagnosing over/underfitting from train vs. test score gap; learning curves conceptually.

**Deliverable shapes to expect:** "build a pipeline that predicts churn and report precision/
recall", "which 3 features drive the model most and does that make business sense", "compare
two models and recommend one, justifying the metric you used to decide".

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

`data_cleaning`, `data_querying`, `eda_visualization`, `ml_modeling` — a task may span more than
one topic (most realistic ones do); list the primary topic first.
