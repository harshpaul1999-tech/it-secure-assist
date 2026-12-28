# Data card

## Summary

`data/knowledge.jsonl` contains 21 concise, original question-answer records for introductory IT and cybersecurity support. Each record has a stable ID, topic, question, answer, primary source title and URL, and a short instruction-tuning conversation. A few records include optional retrieval keywords to improve paraphrase matching. The corpus supports a teaching demo about source-grounded question answering.

`data/evaluation.jsonl` has 12 held-out paraphrased questions and expected concepts. It is not used by the fine-tuning script.

## Collection and processing

Entries were authored as short summaries from primary public references listed in each record. No user conversations, personal information, customer logs, or scraped private pages are included. The source links make review and updating possible. The records use UTF-8 JSON Lines and required keys are checked by parsing the file. Duplicate IDs and empty required text fields should be rejected when the dataset is extended.

The dataset uses original summaries rather than copied passages. The source publisher retains rights to its referenced guidance. Check each source's current content and reuse terms before redistributing substantial source material.

## Intended use

Educational demonstrations and experiments in retrieval, conversational UI, and small-model adapter fine-tuning. It is not intended for security operations, legal/compliance determinations, incident triage, or autonomous action.

## Limitations and risks

- Twenty records do not represent the breadth of IT or cybersecurity practice.
- The content is English-only and weighted toward general security hygiene and web application security.
- Public guidance changes; the dataset is a snapshot and has no automatic freshness guarantee.
- Similarity retrieval can select a related but incomplete entry. Confidence is a lexical similarity score, not probability.
- Fine-tuning on a tiny corpus can overfit and can repeat stale or incomplete advice.
- Human review and a larger blind evaluation set are required before any operational deployment.

## Maintenance

For each update, verify the primary source, note a review date and source version where available, inspect duplicates and malformed records, then rerun the held-out evaluation. Add topics only when supported by credible sources and review by someone qualified in the domain.
