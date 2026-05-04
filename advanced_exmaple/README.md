# Advanced Example — AI-Powered Job Classifier

A small pipeline that takes a job post, scores it with an LLM, decides whether it's relevant for a Python backend developer, and saves the relevant ones.

Implemented twice — once in Python, once as an n8n workflow — so you can compare the two approaches side-by-side.

## Flow

```
job (title, description)
   │
   ▼
[ AI ]  →  score (0–1) + reason
   │
   ▼
[ Decision ]  →  relevant = score >= 0.7
   │
   ▼
[ Action ]
   ├─ relevant   → append to saved_jobs.json
   └─ not        → log and skip
```

## Files

```
advanced_example/
├── README.md
├── notes/
│   ├── input_definition.md   # input contract: {title, description} and why it's minimal
│   ├── sample_inputs.json    # 3 sample jobs: relevant / not relevant / ambiguous
│   └── explanation.md        # Python vs n8n comparison and when to use each
├── python_equivalents/
│   ├── ai.py                 # classify_job() — LLM call with mock fallback
│   ├── decision.py           # decide_job() — threshold-based relevance check
│   └── main.py               # orchestration + saves relevant jobs to saved_jobs.json
└── workflows/
    └── job_classifier.json   # n8n workflow: Webhook → AI → Set → IF → Set
```

## How to Run (Python)

```bash
cd python_equivalents
export OPENAI_API_KEY=sk-...   # optional; falls back to a mock if unset
python main.py
```

## How It Differs from `basic_example`

| | basic_example | advanced_example |
|---|---|---|
| Logic | Plain rule / transform | LLM call + threshold decision |
| Output | Single transformed value | Structured result + side effect (file write) |
| Branching | Linear | Conditional (relevant vs not) |
| Goal | Show 1:1 mapping between Python and n8n nodes | Show how real pipelines combine AI, logic, and persistence |

The basic example is the "hello world" comparison. This one adds the pieces a real workflow actually has: an AI step, a decision, and an action that depends on the decision.
