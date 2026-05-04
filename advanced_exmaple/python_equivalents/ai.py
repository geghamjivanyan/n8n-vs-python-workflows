"""AI layer for the job classification pipeline.

Exposes `classify_job(job)` which scores how relevant a posting is for a
Python backend developer and returns a short reason.
"""

import json
import os

# OpenAI is optional — if it's not installed or no API key is set,
# we fall back to a deterministic mock so the pipeline still runs.
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key-here")
MODEL = "gpt-4o-mini"

PROMPT_TEMPLATE = """You are evaluating job postings for a Python backend developer.

Rate the posting from 0.0 (not relevant) to 1.0 (highly relevant) and give a short reason.

Job title: {title}
Job description: {description}

Respond with ONLY a JSON object in this exact shape:
{{"score": <float 0-1>, "reason": "<one short sentence>"}}"""


def classify_job(job: dict) -> dict:
    """Classify a job post for Python-backend relevance.

    Input:  {"title": str, "description": str}
    Output: {"score": float, "reason": str}
    """
    title = job.get("title", "")
    description = job.get("description", "")

    # No SDK or no real key → use the mock so callers still get a valid response.
    if OpenAI is None or OPENAI_API_KEY == "your-api-key-here":
        return _mock_classify(title, description)

    try:
        client = OpenAI(api_key=OPENAI_API_KEY)
        prompt = PROMPT_TEMPLATE.format(title=title, description=description)

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0,
        )

        raw = response.choices[0].message.content
        data = json.loads(raw)

        # Clamp score into [0, 1] in case the model returns something off-range.
        score = max(0.0, min(1.0, float(data.get("score", 0.0))))
        reason = str(data.get("reason", "")).strip() or "No reason provided."
        return {"score": score, "reason": reason}

    except Exception as e:
        # Any failure (network, parsing, auth) → safe fallback, no crash.
        return {"score": 0.0, "reason": f"AI call failed: {e}"}


def _mock_classify(title: str, description: str) -> dict:
    """Deterministic keyword-based fallback used when no real LLM is available."""
    text = f"{title} {description}".lower()
    keywords = ["python", "backend", "django", "flask", "fastapi", "api"]
    hits = sum(1 for kw in keywords if kw in text)
    score = min(1.0, hits / 3)
    reason = (
        f"Mock classifier matched {hits} Python/backend keyword(s)."
        if hits
        else "Mock classifier found no Python/backend signals."
    )
    return {"score": score, "reason": reason}


if __name__ == "__main__":
    sample = {
        "title": "Senior Backend Engineer",
        "description": "Build scalable APIs in Python using FastAPI and PostgreSQL.",
    }
    print(classify_job(sample))
