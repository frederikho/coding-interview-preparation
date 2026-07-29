# Build a churn-prediction pipeline and choose the right metric

## Business framing

Continuing from the EDA in task 003: the retention team now wants an actual model that scores
every customer's churn risk, so they can target retention offers at the highest-risk accounts
without wasting offers on customers who wouldn't have churned anyway.

## Dataset

`data/churn.csv` — the same dataset (and generator) as `tasks/003_eda_customer_churn`, seed=123.
Target: `churn` (1 = churned). Features: `contract_type`, `tenure_months`, `internet_service`,
`tech_support`, `num_support_calls`, `monthly_charges`, `total_charges`. Drop `customer_id`
before modeling — it's an identifier, not a feature.

## Deliverables

Work in `work.ipynb`.

1. **Split.** `train_test_split` with `test_size=0.2`, `stratify=` on the target, fixed
   `random_state`. State in one sentence why stratifying matters here given the ~43% churn rate.
2. **Baseline.** Compute the accuracy of a naive "always predict the majority class" baseline.
   Keep this number visible — every later metric should be read relative to it.
3. **Pipeline.** Build a single `sklearn.pipeline.Pipeline` combining a `ColumnTransformer`
   (one-hot encode the categoricals: `contract_type`, `internet_service`, `tech_support`; scale
   the numerics: `tenure_months`, `num_support_calls`, `monthly_charges`, `total_charges`) with a
   classifier. Fit it — and only it, no manual preprocessing outside the pipeline — on the
   training set.
4. **Two models.** Fit both a `LogisticRegression` and a `RandomForestClassifier` through the
   same pipeline shape. For each, report on the test set: accuracy, precision, recall, F1, and
   ROC-AUC (`classification_report` + `roc_auc_score`).
5. **Pick a metric, pick a model.** In markdown: given the business goal (target retention
   offers at real churners, don't waste them on false positives, but also don't want to miss too
   many actual churners), which single metric would you optimize for, and which of the two
   models would you ship? Justify both in 2-3 sentences.
6. **Feature importance.** For whichever model you picked, extract and plot feature importance
   (`.feature_importances_` for the forest, or `.coef_` magnitude for logistic regression, run
   on the *transformed* feature names from the `ColumnTransformer`). Does it agree with task
   003's EDA pitch?
7. **One tuning pass.** Run a small `GridSearchCV` (2-3 hyperparameters, small grid — this
   should take well under a minute) on your chosen model, using the metric from step 5 as the
   scoring function. Report whether it improved over the untuned version.

## Notes

- The whole point of using a `Pipeline` + `ColumnTransformer` here is to make it impossible to
  leak test-set information into preprocessing — fit everything through `.fit(X_train, y_train)`
  only.
- Getting feature names back out of a fitted `ColumnTransformer` after one-hot encoding
  (`get_feature_names_out()`) is a real, commonly-needed skill — don't skip it by hand-labeling.
