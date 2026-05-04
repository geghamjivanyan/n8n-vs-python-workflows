# Job Classifier Pipeline — Python vs n8n

## Problem

Given a job post (`title`, `description`), use an LLM to score how relevant it is for a Python backend developer (0–1) with a short reason, then apply a threshold to decide whether the job is relevant.

Same logic, two implementations: a Python script and an n8n workflow.

## Python Approach

Three small modules wired together by a script:

- `ai.py` — calls the LLM, parses the JSON response, returns `{score, reason}`. Falls back to a mock when no API key is set.
- `decision.py` — applies the threshold (`score >= 0.7`) and returns `{relevant, score, threshold}`.
- `main.py` — orchestrates: input → AI → decision → final output.

The pipeline is plain function calls. Each step is independently testable, the threshold is a single tunable constant, and swapping the LLM provider is a one-file change.

### Pros
- Flexible — any control flow, retries, batching, custom parsing.
- Reusable — modules import cleanly into other services or tests.
- Full control over prompts, errors, and dependencies.

### Cons
- More setup: env, deps, runtime.
- More code to read before the flow is obvious.
- No visual representation — flow lives in your head.

## n8n Approach

Five nodes on a canvas:

- **Webhook** — receives `POST /job` with `{title, description}`.
- **AI node** — sends the prompt, returns JSON.
- **Set node** — parses score/reason out of the model response.
- **IF node** — branches on `score >= 0.7`.
- **Set nodes** (×2) — format the final payload for each branch.

The data flow is the diagram. No imports, no entrypoint, no glue code.

### Pros
- Fast to build — minutes, not a project skeleton.
- Easy to visualize — the graph *is* the documentation.
- Less boilerplate — auth, retries, and HTTP triggers are built in.

### Cons
- Limited flexibility — anything past trivial branching gets awkward.
- Logic is hard to reuse outside the workflow (no real import story).
- Versioning, testing, and code review are weaker than in a repo.

## Key Insight

This is not about replacing Python with n8n, or vice versa.

It’s about choosing the right tool for the job:
- **Workflows** are good at orchestration — moving data between systems.
- **Code** is good at logic — decisions, transformations, abstractions.

The AI call and the threshold check are the same in both. The difference is what surrounds them: a script you can unit-test, or a graph you can hand to a non-engineer.

## When to Use Each

**Use n8n when:**
- You're wiring automations across SaaS tools (Slack, Sheets, CRMs).
- The pipeline is mostly integrations with light logic.
- Non-engineers need to see or edit the flow.

**Use Python when:**
- Logic is non-trivial — multi-step reasoning, dynamic branching, custom parsing.
- The code needs to be reused, imported, or shipped as part of a larger system.
- Performance, testing, or strict version control matter.

A common pattern: n8n triggers and integrates, Python handles the hard part via an HTTP call.
