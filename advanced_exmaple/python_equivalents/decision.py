"""Decision layer for the job classification pipeline.

Turns the AI's numeric score into a boolean relevance decision.
"""


def decide_job(score: float, threshold: float = 0.7) -> dict:
    """Decide whether a job is relevant based on its AI score.

    The threshold defines the minimum score required for a job to count
    as relevant. It exists so downstream steps (notify, save, route) can
    act on a boolean instead of reasoning about raw floats — and so the
    cutoff is tunable in one place without touching the AI layer.

    A higher threshold = stricter (fewer false positives, more misses).
    A lower threshold  = looser (more matches, more noise).
    """
    relevant = score >= threshold
    return {
        "relevant": relevant,
        "score": score,
        "threshold": threshold,
    }


if __name__ == "__main__":
    print(decide_job(0.85))  # relevant
    print(decide_job(0.42))  # not relevant
