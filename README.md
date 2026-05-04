# n8n vs Python (FastAPI) Workflows

Side-by-side examples that solve the same problem two ways: as a hand-written FastAPI service and as an n8n visual workflow. The goal is a practical reference for deciding when low-code automation is enough and when real code earns its keep.

## Purpose

- Compare developer experience, flexibility, and operational cost of both approaches.
- Provide working, copy-pasteable examples — not toy snippets.
- Help teams choose the right tool per use case rather than picking one as a default.

## Structure

```
.
├── basic_example/        # Webhook → Telegram (1:1 mapping, no AI)
│   ├── python_equivalents/telegram_alert.py
│   ├── workflows/telegram_alert.json
│   └── notes/
├── advanced_example/     # AI job classifier pipeline (LLM + decision logic)
│   ├── python_equivalents/   # ai.py, decision.py, main.py, saved_jobs.json
│   ├── workflows/job_classifier.json
│   └── notes/
├── comparison.md         # Pros/cons breakdown
└── README.md
```

## Basic Example: Webhook → Telegram

Both implementations expose `POST /alert` with a JSON body `{ "message": "..." }` and forward a formatted alert to a Telegram chat.

**FastAPI** — `basic_example/python_equivalents/telegram_alert.py`

```bash
export TELEGRAM_BOT_TOKEN=...
export TELEGRAM_CHAT_ID=...
uvicorn telegram_alert:app --reload
curl -X POST http://localhost:8000/alert \
  -H "Content-Type: application/json" \
  -d '{"message":"deploy finished"}'
```

**n8n** — `basic_example/workflows/telegram_alert.json`

1. Import the JSON into your n8n instance.
2. Attach Telegram credentials and set the chat ID.
3. Activate the workflow and POST to the webhook URL n8n provides.

Both return on success; both surface upstream errors. Same contract, different engines.

## Advanced Example — AI Job Classifier Pipeline

A more realistic comparison built around an LLM. Both implementations accept a job post `{ "title": "...", "description": "..." }` and run it through the same three steps:

1. **AI classification** — an LLM scores the post for Python-backend relevance and returns `{ score (0–1), reason }`.
2. **Decision threshold** — `score >= 0.7` flips a boolean: relevant or not. The cutoff lives in one place and is trivially tunable.
3. **Action** — relevant jobs are persisted; the rest are logged and skipped.

**Python** — `advanced_example/python_equivalents/` splits the pipeline into `ai.py` (LLM call + mock fallback), `decision.py` (threshold), and `main.py` (orchestration + file write to `saved_jobs.json`).

**n8n** — `advanced_example/workflows/job_classifier.json` wires the same flow as a webhook → AI node → Set → IF → Set graph.

Why it matters: the basic example shows that simple integrations map cleanly between the two tools. The advanced example shows where they diverge — once you add LLM prompts, branching logic, and persistence, code becomes easier to test, version, and reuse, while the workflow stays easier to visualize and hand off. See [`advanced_example/README.md`](./advanced_example/README.md) and [`advanced_example/notes/explanation.md`](./advanced_example/notes/explanation.md) for the full breakdown.

## Key Takeaway

Use **n8n** for integration-heavy glue, fast iteration, and flows non-engineers should be able to read. Use **FastAPI** when logic is non-trivial, performance matters, or the endpoint belongs in a versioned, tested product. They are complementary — n8n orchestrates, FastAPI handles the parts that deserve real code.

See [`comparison.md`](./comparison.md) for the full pros/cons breakdown.

## Advanced Example — AI Job Classifier Pipeline

This example demonstrates:
- AI-based job classification (score + reason)
- A decision layer using a threshold
- A comparison between Python and n8n approaches

It highlights the difference between:
- writing code (Python)
- orchestrating workflows (n8n)
