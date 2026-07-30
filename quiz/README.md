# MCQ quiz

`quiz.html` is a self-contained, offline quiz page for the concept-check / multiple-choice
portion of the real assessment (probability & statistics, ML fundamentals, model evaluation).
Open it directly in a browser — no server needed:

```bash
open quiz/quiz.html        # macOS
xdg-open quiz/quiz.html    # Linux
```

Answer any option and it reveals the correct answer + explanation immediately, right there —
no separate "reveal" step, matching how you'd want to drill concept questions (unlike the coding
tasks in `tasks/`, where solutions stay hidden until you deliberately reveal them). There's also
a "just show me the answer" link per question if you don't want to guess first. Use the topic
filter and shuffle button to mix things up.

## Adding more questions

`questions.yaml` is the source of truth — a flat list of question objects. To add questions:

1. Append entries to `questions.yaml` (schema and guidance are documented at the top of that
   file). Hand this off to an LLM freely — e.g.:

   > Read `CURRICULUM.md` and `quiz/questions.yaml` in this repo. Add 5 new MCQ questions to
   > `questions.yaml` covering `[topic/subtopic, e.g. "hypothesis testing pitfalls" or
   > "regression assumptions"]`, following the existing schema and explanation style (explain
   > *why*, not just restate the correct answer; include a plausible-but-wrong distractor, not
   > just obviously-wrong options).

2. Rebuild the HTML:
   ```bash
   python tools/build_quiz.py
   ```
3. Open `quiz/quiz.html` and check the new questions render correctly.

Current topics: `ml_fundamentals`, `model_evaluation`, `probability_statistics`. Add a new topic
by just using a new `topic:` value — `tools/build_quiz.py` picks up whatever's in the data (add
a friendly label to `TOPIC_LABELS` in the script if you want nicer display text than the raw
slug).
