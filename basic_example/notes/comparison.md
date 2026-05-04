# FastAPI vs n8n: Building an Alert Webhook

## Problem

Expose an HTTP endpoint that accepts a JSON payload with a `message`, formats it, and forwards it to Telegram. Simple in scope, but representative of the glue work that sits between systems every day.

## FastAPI Approach

A small Python service with one route that calls Telegram's HTTP API.

**Pros**
- Full control: typing, validation (Pydantic), middleware, tests, logging.
- Versioned in git like any other code; easy code review and rollback.
- Cheap to run anywhere Python runs (container, Lambda, VM).
- No vendor lock-in — swap Telegram for Slack with a few lines.
- Trivial to unit-test and mock.

**Cons**
- You own the boilerplate: dependencies, Dockerfile, deploy pipeline, secrets, monitoring.
- Every new integration is more code (auth, retries, rate limits).
- Non-developers can't tweak the flow without a PR.

## n8n Approach

A visual workflow: Webhook → Set → Telegram, configured in the UI.

**Pros**
- Minutes from idea to running endpoint; no code, no deploy.
- 400+ pre-built integrations with credentials handled by the platform.
- Built-in retries, execution history, and error workflows.
- Non-developers can read and edit the flow.

**Cons**
- Logic lives in JSON exports — diffs are noisy and code review is awkward.
- Testing is mostly manual; no real unit tests.
- Performance and cold-start depend on the n8n host.
- Complex branching gets messy fast; expressions are a mini-language of their own.
- Self-hosting adds ops work; cloud plans add cost per execution.

## Conclusion

Reach for **n8n** when the task is integration-heavy, changes often, or needs to be visible to non-engineers — internal automations, notifications, lightweight ETL.

Reach for **FastAPI** when the logic is non-trivial, latency or throughput matters, or the endpoint is part of a real product that needs tests, observability, and CI. The two compose well: n8n for orchestration, FastAPI for the bits that deserve real code.
