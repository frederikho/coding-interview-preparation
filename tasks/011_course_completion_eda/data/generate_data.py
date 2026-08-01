"""Generate data/course_activity.csv — a synthetic online-course dataset with real, discoverable
signal for what predicts completion. Variant of tasks/003_.../ (same EDA skills, new story).

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 456


def main():
    rng = np.random.default_rng(SEED)
    n = 1800

    enrollment_type = rng.choice(
        ["Self-paced", "Cohort", "Bootcamp"], size=n, p=[0.5, 0.3, 0.2]
    )
    weeks_enrolled = np.clip(rng.exponential(scale=6, size=n), 0.5, 30).round(1)
    num_videos_watched = rng.poisson(lam=18, size=n)
    quiz_score_avg = np.clip(rng.normal(70, 15, size=n), 0, 100).round(1)
    forum_posts = rng.poisson(lam=1.2, size=n)

    logit = (
        -1.0
        + np.where(enrollment_type == "Bootcamp", 1.4, 0.0)
        + np.where(enrollment_type == "Cohort", 0.6, 0.0)
        + 0.05 * weeks_enrolled
        + 0.04 * num_videos_watched
        + 0.02 * (quiz_score_avg - 70)
        + 0.15 * forum_posts
    )
    p_complete = 1 / (1 + np.exp(-logit))
    completed = (rng.random(n) < p_complete).astype(int)

    df = pd.DataFrame({
        "student_id": np.arange(1, n + 1),
        "enrollment_type": enrollment_type,
        "weeks_enrolled": weeks_enrolled,
        "num_videos_watched": num_videos_watched,
        "quiz_score_avg": quiz_score_avg,
        "forum_posts": forum_posts,
        "completed": completed,
    })

    df.to_csv("data/course_activity.csv", index=False)
    print(f"Wrote data/course_activity.csv, n={len(df)}, completion_rate={df['completed'].mean():.2%}")


if __name__ == "__main__":
    main()
