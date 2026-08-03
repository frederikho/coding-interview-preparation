#!/usr/bin/env python3
"""Render quiz/questions.yaml into a self-contained quiz/quiz.html.

Run after editing questions.yaml (by hand or via an LLM):

    python tools/build_quiz.py

The HTML is fully self-contained (no external requests, no build step needed to view it) — just
open quiz/quiz.html directly in a browser. Answering any option reveals the correct answer and
explanation immediately, per question.
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_PATH = ROOT / "quiz" / "questions.yaml"
OUTPUT_PATH = ROOT / "quiz" / "quiz.html"

TOPIC_LABELS = {
    "ml_fundamentals": "ML Fundamentals",
    "model_evaluation": "Model Evaluation",
    "probability_statistics": "Probability & Statistics",
    "data_processing": "Data Processing",
}

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data Science Coding Test — MCQ Quiz</title>
<style>
  :root {
    --bg: #f7f7f8; --card: #ffffff; --text: #1a1a1a; --muted: #6b6b76;
    --border: #e2e2e6; --accent: #4f46e5; --correct: #15803d; --correct-bg: #dcfce7;
    --wrong: #b91c1c; --wrong-bg: #fee2e2; --badge-bg: #ede9fe; --badge-text: #4f46e5;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #14141a; --card: #1e1e26; --text: #e8e8ec; --muted: #9a9aa5;
      --border: #33333d; --accent: #818cf8; --correct: #4ade80; --correct-bg: #14321f;
      --wrong: #f87171; --wrong-bg: #3a1616; --badge-bg: #2a2540; --badge-text: #a5b4fc;
    }
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 2rem 1rem 5rem; background: var(--bg); color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    line-height: 1.5;
  }
  .wrap { max-width: 760px; margin: 0 auto; }
  h1 { font-size: 1.4rem; margin-bottom: 0.25rem; }
  .subtitle { color: var(--muted); font-size: 0.9rem; margin-bottom: 1.5rem; }
  .controls {
    display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 0.75rem 1rem; margin-bottom: 1.5rem; position: sticky; top: 0.5rem; z-index: 10;
  }
  select, button {
    font: inherit; padding: 0.4rem 0.7rem; border-radius: 6px; border: 1px solid var(--border);
    background: var(--bg); color: var(--text); cursor: pointer;
  }
  button.primary { background: var(--accent); color: white; border-color: var(--accent); }
  .score { margin-left: auto; font-size: 0.9rem; color: var(--muted); white-space: nowrap; }
  .score strong { color: var(--text); }
  .card {
    background: var(--card); border: 1px solid var(--border); border-radius: 12px;
    padding: 1.25rem 1.25rem 1rem; margin-bottom: 1rem;
  }
  .meta { display: flex; gap: 0.5rem; align-items: center; margin-bottom: 0.6rem; }
  .badge {
    font-size: 0.72rem; font-weight: 600; padding: 0.15rem 0.55rem; border-radius: 999px;
    background: var(--badge-bg); color: var(--badge-text); white-space: nowrap;
  }
  .subtopic { font-size: 0.78rem; color: var(--muted); }
  .qtext { font-size: 1rem; margin: 0 0 0.9rem; white-space: pre-wrap; }
  .options { display: flex; flex-direction: column; gap: 0.45rem; }
  .option {
    text-align: left; padding: 0.55rem 0.8rem; border-radius: 8px; border: 1px solid var(--border);
    background: var(--bg); color: var(--text); cursor: pointer; font-size: 0.92rem;
  }
  .option:hover:not(:disabled) { border-color: var(--accent); }
  .option:disabled { cursor: default; }
  .option.correct { border-color: var(--correct); background: var(--correct-bg); color: var(--correct); font-weight: 600; }
  .option.wrong { border-color: var(--wrong); background: var(--wrong-bg); color: var(--wrong); font-weight: 600; }
  .reveal-link {
    background: none; border: none; color: var(--accent); font-size: 0.82rem; padding: 0.3rem 0;
    text-decoration: underline; cursor: pointer; margin-top: 0.4rem;
  }
  .explanation {
    margin-top: 0.75rem; padding: 0.7rem 0.9rem; border-radius: 8px; background: var(--bg);
    border: 1px solid var(--border); font-size: 0.88rem; color: var(--muted); display: none;
  }
  .explanation.shown { display: block; }
  .explanation strong { color: var(--text); }
  .hidden { display: none !important; }
  footer { text-align: center; color: var(--muted); font-size: 0.78rem; margin-top: 2rem; }
</style>
</head>
<body>
<div class="wrap">
  <h1>Data Science Coding Test — MCQ Quiz</h1>
  <div class="subtitle">
    %%COUNT%% questions. Answer any option to see the correct answer and explanation
    immediately. Data source: <code>quiz/questions.yaml</code> — add more questions there, then
    <code>python tools/build_quiz.py</code> to regenerate this page.
  </div>
  <div class="controls">
    <select id="topicFilter">
      <option value="all">All topics</option>
      %%TOPIC_OPTIONS%%
    </select>
    <button id="shuffleBtn">Shuffle</button>
    <button id="resetBtn">Reset progress</button>
    <div class="score">Answered: <strong id="answeredCount">0</strong>/<span id="visibleCount">%%COUNT%%</span> &middot; Correct: <strong id="correctCount">0</strong></div>
  </div>
  <div id="quiz"></div>
  <footer>Self-contained, offline, no data leaves this page.</footer>
</div>

<script id="questions-data" type="application/json">%%QUESTIONS_JSON%%</script>
<script>
const QUESTIONS = JSON.parse(document.getElementById('questions-data').textContent);
const TOPIC_LABELS = %%TOPIC_LABELS_JSON%%;
let order = QUESTIONS.map((_, i) => i);
let answered = {}; // qid -> chosen index

function letterFor(i) { return String.fromCharCode(65 + i); }

function render() {
  const filter = document.getElementById('topicFilter').value;
  const quizEl = document.getElementById('quiz');
  quizEl.innerHTML = '';
  let visible = 0;

  order.forEach((idx, displayIdx) => {
    const q = QUESTIONS[idx];
    if (filter !== 'all' && q.topic !== filter) return;
    visible++;

    const card = document.createElement('div');
    card.className = 'card';

    const meta = document.createElement('div');
    meta.className = 'meta';
    const badge = document.createElement('span');
    badge.className = 'badge';
    badge.textContent = TOPIC_LABELS[q.topic] || q.topic;
    meta.appendChild(badge);
    const subtopic = document.createElement('span');
    subtopic.className = 'subtopic';
    subtopic.textContent = q.subtopic.replace(/_/g, ' ');
    meta.appendChild(subtopic);
    card.appendChild(meta);

    const qtext = document.createElement('div');
    qtext.className = 'qtext';
    qtext.textContent = `${visible}. ${q.question}`;
    card.appendChild(qtext);

    const optionsEl = document.createElement('div');
    optionsEl.className = 'options';
    const explanation = document.createElement('div');
    explanation.className = 'explanation';
    const explanationLabel = document.createElement('strong');
    explanationLabel.textContent = 'Explanation: ';
    explanation.appendChild(explanationLabel);
    explanation.appendChild(document.createTextNode(q.explanation));

    function reveal(chosenIdx) {
      if (answered[q.id] !== undefined) return;
      answered[q.id] = chosenIdx;
      Array.from(optionsEl.children).forEach((btn, i) => {
        btn.disabled = true;
        if (i === q.correct) btn.classList.add('correct');
        else if (i === chosenIdx) btn.classList.add('wrong');
      });
      explanation.classList.add('shown');
      updateScore();
    }

    q.options.forEach((opt, i) => {
      const btn = document.createElement('button');
      btn.className = 'option';
      btn.textContent = `${letterFor(i)}. ${opt}`;
      btn.addEventListener('click', () => reveal(i));
      optionsEl.appendChild(btn);
    });
    card.appendChild(optionsEl);

    const revealLink = document.createElement('button');
    revealLink.className = 'reveal-link';
    revealLink.textContent = 'Just show me the answer';
    revealLink.addEventListener('click', () => reveal(-1));
    card.appendChild(revealLink);

    card.appendChild(explanation);

    if (answered[q.id] !== undefined) {
      reveal(answered[q.id]);
      revealLink.classList.add('hidden');
    } else {
      revealLink.addEventListener('click', () => revealLink.classList.add('hidden'));
    }

    quizEl.appendChild(card);
  });

  document.getElementById('visibleCount').textContent = visible;
  updateScore();
}

function updateScore() {
  const filter = document.getElementById('topicFilter').value;
  const visibleIds = QUESTIONS.filter(q => filter === 'all' || q.topic === filter).map(q => q.id);
  const answeredVisible = visibleIds.filter(id => answered[id] !== undefined);
  const correctVisible = answeredVisible.filter(id => {
    const q = QUESTIONS.find(qq => qq.id === id);
    return answered[id] === q.correct;
  });
  document.getElementById('answeredCount').textContent = answeredVisible.length;
  document.getElementById('correctCount').textContent = correctVisible.length;
}

document.getElementById('topicFilter').addEventListener('change', render);
document.getElementById('shuffleBtn').addEventListener('click', () => {
  for (let i = order.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  render();
});
document.getElementById('resetBtn').addEventListener('click', () => {
  answered = {};
  render();
});

render();
</script>
</body>
</html>
"""


def _validate_string_fields(questions):
    """Catch a specific, easy-to-hit YAML footgun before it ships: a list item like
    `- Some label: rest of the sentence` parses as a one-key mapping, not a plain string, because
    of the unquoted colon-space. That silently turns into "[object Object]" in the rendered page
    instead of the option text. Fail loudly here instead, with the offending question id.
    """
    errors = []
    for q in questions:
        for field in ("question", "explanation"):
            if not isinstance(q.get(field), str):
                errors.append(f"{q.get('id', '?')}: '{field}' is not a plain string (got {type(q.get(field)).__name__}) — check for an unquoted colon")
        for i, opt in enumerate(q.get("options") or []):
            if not isinstance(opt, str):
                errors.append(f"{q.get('id', '?')}: option {i} is not a plain string (got {type(opt).__name__}) — likely an unquoted 'label: text' colon in that list item; quote the whole option")
        correct = q.get("correct")
        n_options = len(q.get("options") or [])
        if not isinstance(correct, int) or not (0 <= correct < n_options):
            errors.append(f"{q.get('id', '?')}: 'correct' ({correct!r}) is not a valid index into its {n_options} options")
    if errors:
        sys.exit("error: questions.yaml has malformed question(s):\n  " + "\n  ".join(errors))


def main():
    data = yaml.safe_load(QUESTIONS_PATH.read_text())
    questions = data.get("questions") or []
    if not questions:
        sys.exit(f"error: no questions found in {QUESTIONS_PATH}")

    ids = [q["id"] for q in questions]
    if len(ids) != len(set(ids)):
        sys.exit("error: duplicate question ids in questions.yaml")

    _validate_string_fields(questions)

    topics = sorted({q["topic"] for q in questions})
    topic_options = "\n      ".join(
        f'<option value="{t}">{TOPIC_LABELS.get(t, t)}</option>' for t in topics
    )

    html = (
        HTML_TEMPLATE
        .replace("%%COUNT%%", str(len(questions)))
        .replace("%%TOPIC_OPTIONS%%", topic_options)
        .replace("%%QUESTIONS_JSON%%", json.dumps(questions))
        .replace("%%TOPIC_LABELS_JSON%%", json.dumps(TOPIC_LABELS))
    )

    OUTPUT_PATH.write_text(html)
    print(f"Wrote {OUTPUT_PATH.relative_to(ROOT)} ({len(questions)} questions, {len(topics)} topics)")


if __name__ == "__main__":
    main()
