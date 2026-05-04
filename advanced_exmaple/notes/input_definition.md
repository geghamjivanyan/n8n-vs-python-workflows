# Job Classification Pipeline — Input Definition

## Minimal Job Input

The pipeline accepts a single job post object with only two fields:

- `title` (string) — the role's headline.
- `description` (string) — the full free-text body of the posting.

## JSON Example

```json
{
  "title": "Senior Backend Engineer",
  "description": "We are looking for a backend engineer with experience in Python and distributed systems to build scalable APIs."
}
```

## Field Explanations

- **title**: Short, human-readable name of the job. Used as a quick identifier and a high-signal input for classification.
- **description**: Full body text of the posting (responsibilities, requirements, context). Primary source for downstream extraction, classification, and enrichment.

## Why Keep the Input Minimal

A two-field contract keeps the pipeline source-agnostic: any scraper, job board export, or manual entry can produce it without field mapping. Structured attributes like salary, location, seniority, or tech stack are derived downstream (e.g. by an LLM step) from `description`, so adding them upfront would duplicate data and tightly couple every producer to the schema. Minimal in, structured out.
