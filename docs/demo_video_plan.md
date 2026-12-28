# Demo video plan (3–4 minutes)

1. **0:00–0:25 — Goal:** Introduce Technology and IT as the selected industry and the cloud/application-security support scope.
2. **0:25–0:55 — Data:** Show the JSONL schema, source URLs, data card, and separate evaluation file. Explain that entries are original summaries of public guidance.
3. **0:55–1:50 — Bot:** Launch `streamlit run app.py`. Ask “What should I do with a suspicious email?” and “How can developers reduce SQL injection risk?” Show cited sources and similarity score.
4. **1:50–2:15 — Guardrail:** Ask an unrelated or unsupported question. Show that the bot abstains and offers relevant topics.
5. **2:15–2:50 — Evaluation:** Run `python evaluate.py`. Explain what evidence coverage means and why it is not answer accuracy.
6. **2:50–3:25 — Fine-tuning:** Show the Colab GPU/T4 setup and `training/train_lora.py --epochs 3`. Explain that the command trains at run time; do not display an untrained adapter as a completed result.
7. **3:25–3:45 — Limits:** State that it is an educational prototype, sources should be checked, and operational incident response belongs to the organization’s security team.

Record only actual outputs from the run. If model training has not been executed, demonstrate the setup and label it as planned/optional.
