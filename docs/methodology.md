# Methodology and evaluation plan

## Research question

Can a compact source-backed IT security knowledge set provide useful answers to introductory questions, and how does optional supervised LoRA adaptation compare with a retrieval-only baseline?

## Architecture

1. Curate short Q&A records with primary source metadata.
2. Vectorize question, topic, and answer with unigram/bigram TF-IDF.
3. Retrieve the most similar entries by cosine similarity.
4. Abstain below a configurable similarity threshold. Otherwise show one or two retrieved answers and their sources.
5. Optionally fine-tune a small instruction model with 4-bit LoRA on the curated question/answer records. Keep retrieval in the product as the evidence path.

## Data quality measures

Check JSONL parseability, required fields, stable unique IDs, non-empty text, valid source URLs, duplicate content, topic coverage, and source freshness. Keep the held-out evaluation file separate from the training data.

## Validation

`evaluate.py` reports evidence coverage, presence of expected terms in the top retrieved record, and mean TF-IDF similarity on 12 held-out prompts. These automated metrics are diagnostics only. A capstone report should also recruit a reviewer to rate each answer from 1–5 for correctness, relevance, source support, clarity, and safe handling. Include unsupported and out-of-scope questions to measure abstention. Report examples of both success and failure; do not present retrieval coverage as answer accuracy.

## Training controls

The default is three epochs, with a hard maximum of 25. The model trains only on the training corpus. Record actual runtime, versions, model revision, GPU, loss trace, and checkpoints from the real run. This repository does not include a trained checkpoint and makes no claim that training has already occurred.
