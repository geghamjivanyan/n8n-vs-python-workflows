"""Main orchestration for the job classification pipeline.

Run as a script:
    python main.py

Flow:
    job → classify_job (AI) → decide_job (threshold) → final result
"""

import json
import os

from ai import classify_job
from decision import decide_job

SAVED_JOBS_FILE = "saved_jobs.json"


def save_relevant_job(result: dict, path: str = SAVED_JOBS_FILE) -> None:
    """Append a relevant job result to a JSON file (creates the file if missing)."""
    # Load existing list, or start fresh if the file doesn't exist / is empty.
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            try:
                jobs = json.load(f)
            except json.JSONDecodeError:
                jobs = []
    else:
        jobs = []

    jobs.append(result)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)


def run_pipeline(job: dict) -> dict:
    """Run a job through the AI + decision layers and return the combined result."""
    # Step 1 — Ask the AI layer to score the job and explain why.
    ai_result = classify_job(job)

    # Step 2 — Apply the threshold to turn the score into a boolean decision.
    decision = decide_job(ai_result["score"])

    # Step 3 — Build the final flat result expected by downstream consumers.
    return {
        "title": job["title"],
        "score": ai_result["score"],
        "reason": ai_result["reason"],
        "relevant": decision["relevant"],
    }


if __name__ == "__main__":
    # Sample job input — matches the minimal {title, description} contract.
    job = {
        "title": "Backend Engineer",
        "description": "We are looking for a Python developer with FastAPI experience to build and scale our backend services.",
    }

    result = run_pipeline(job)

    # Pretty-print the final result so it's easy to read in the terminal.
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # Persist relevant jobs; otherwise just log that we skipped it.
    if result["relevant"]:
        save_relevant_job(result)
        print(f"[saved] '{result['title']}' → {SAVED_JOBS_FILE}")
    else:
        print(f"[skipped] '{result['title']}' not relevant (score={result['score']})")
