# n8n vs Python (FastAPI) Workflows

Side-by-side examples that solve the same problem two ways: as a hand-written FastAPI service and as an n8n visual workflow. The goal is a practical reference for deciding when low-code automation is enough and when real code earns its keep.

## Purpose

- Compare developer experience, flexibility, and operational cost of both approaches.
- Provide working, copy-pasteable examples — not toy snippets.
- Help teams choose the right tool per use case rather than picking one as a default.

## Structure

```
.
├── telegram_alert.py     # FastAPI implementation
├── alert_workflow.json   # n8n workflow export
├── comparison.md         # Pros/cons breakdown
└── README.md
```

## Example: Webhook → Telegram

Both implementations expose `POST /alert` with a JSON body `{ "message": "..." }` and forward a formatted alert to a Telegram chat.

**FastAPI** — `telegram_alert.py`

```bash
export TELEGRAM_BOT_TOKEN=...
export TELEGRAM_CHAT_ID=...
uvicorn telegram_alert:app --reload
curl -X POST http://localhost:8000/alert \
  -H "Content-Type: application/json" \
  -d '{"message":"deploy finished"}'
```

**n8n** — `alert_workflow.json`

1. Import the JSON into your n8n instance.
2. Attach Telegram credentials and set the chat ID.
3. Activate the workflow and POST to the webhook URL n8n provides.

Both return on success; both surface upstream errors. Same contract, different engines.

## Key Takeaway

Use **n8n** for integration-heavy glue, fast iteration, and flows non-engineers should be able to read. Use **FastAPI** when logic is non-trivial, performance matters, or the endpoint belongs in a versioned, tested product. They are complementary — n8n orchestrates, FastAPI handles the parts that deserve real code.

See [`comparison.md`](./comparison.md) for the full pros/cons breakdown.
