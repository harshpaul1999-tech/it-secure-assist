# IT Secure Assist

An industry-specific LLM capstone for **Technology and Information Technology (IT)**. IT Secure Assist answers introductory cloud and application security questions with citations to a compact, auditable knowledge base. It includes a Streamlit demo, a retrieval baseline, an optional Hugging Face LoRA fine-tuning pipeline, a Colab setup guide, and a held-out evaluation set.

The project takes inspiration from the [Awesome Industry Domain-Specific LLM catalogue](https://github.com/Sammindinventory/Awesome-Industry-Domain-Specific-LLM): focus one bot on one industry and document its model, dataset, and demo. IT Secure Assist is an original capstone implementation; it does not copy files from that catalogue.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The demo runs without downloading a model: it retrieves relevant, source-linked entries from `data/knowledge.jsonl`. This retrieval-first baseline is intentional; a small dataset is not enough to teach an LLM reliable security facts from scratch.

## Project map

| Path | Purpose |
|---|---|
| `data/knowledge.jsonl` | Curated IT security knowledge and training examples, each with source URLs |
| `data/evaluation.jsonl` | Held-out questions and expected concepts for evaluation |
| `it_secure_assist/retrieval.py` | TF-IDF retrieval and confidence-aware response assembly |
| `app.py` | Streamlit chat interface |
| `training/train_lora.py` | Optional supervised QLoRA fine-tuning with Hugging Face |
| `training/colab_setup.md` | T4 Colab instructions and limits |
| `training/IT_Secure_Assist_Colab.ipynb` | Ready-to-run Colab notebook |
| `evaluate.py` | Retrieval coverage and evidence evaluation report |
| `docs/` | Data card, methodology, and demo video plan |

## Data and method

The knowledge base contains concise, original summaries of public guidance from NIST, CISA, OWASP, and the Python documentation. Each record contains an ID, topic, question, answer, source title, source URL, and a source-backed training conversation. The data card documents inclusion and cleaning rules, scope, and limitations. The dataset is intentionally modest and transparent; it is a teaching corpus, not a comprehensive security reference.

The runnable bot uses local TF-IDF retrieval and only returns answers when there is a sufficiently relevant match. It displays supporting sources and asks the user to rephrase when evidence is weak. This lets students demonstrate the bot immediately and establish a measurable baseline before comparing it with a tuned model.

## Fine-tuning

The optional training pipeline tunes `Qwen/Qwen2.5-0.5B-Instruct` using 4-bit LoRA adapters. Training is capped at 3 epochs by default (well below the course maximum of 25), uses the training split only, and saves an adapter checkpoint. Use a GPU runtime; see [`training/colab_setup.md`](training/colab_setup.md). Fine-tuning is an experiment and does not replace retrieval or source checks. Compare the tuned model to the retrieval baseline on the held-out set before making performance claims.

## Evaluation

Run:

```bash
python evaluate.py
```

The report measures whether each held-out query retrieves relevant evidence, plus mean top-result similarity. These are retrieval metrics, not proof that generated answers are correct. The evaluation set is kept separate from the training JSONL. For a stronger submission, have a human reviewer score answer correctness, relevance, citation support, and abstention on a larger blind set.

## Example questions

- What are the functions in NIST CSF 2.0?
- What should I do with a suspected phishing email?
- Why use parameterized SQL queries?
- How should an organization start improving cybersecurity risk management?
- What is the purpose of the OWASP Top 10?

## Demo video plan

See [`docs/demo_video_plan.md`](docs/demo_video_plan.md) for a 3–4 minute recording script, example prompts, and a checklist for showing the app, citations, abstention, evaluation, and training workflow.

## Responsible use

Educational guidance only. This bot is not an incident-response service, penetration-testing tool, or substitute for qualified security staff. Do not paste secrets, credentials, personal data, or proprietary incident details. Verify operational decisions against the linked primary sources and your organization’s policies. The corpus is not a live threat feed and can become outdated.

## License

MIT for the original code and original dataset summaries in this repository. Referenced standards and guidance remain the property of their respective publishers; source links are provided for attribution and verification.
