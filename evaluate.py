"""Report retrieval coverage against held-out expected concepts."""
import json
from pathlib import Path

from it_secure_assist.retrieval import KnowledgeBase

ROOT = Path(__file__).parent
kb = KnowledgeBase(ROOT / "data" / "knowledge.jsonl")
cases = [json.loads(line) for line in (ROOT / "data" / "evaluation.jsonl").read_text().splitlines() if line]
hits = 0
concept_hits = 0
scores = []
print("IT Secure Assist · held-out retrieval evaluation")
print(f"Cases: {len(cases)}")
for case in cases:
    matches = kb.search(case["question"], limit=1)
    top = matches[0] if matches else None
    retrieved = f"{top.item['id']} ({top.score:.3f})" if top else "no match"
    hit = bool(top and top.score >= kb.threshold)
    text = " ".join([top.item["answer"], top.item["question"]]).lower() if top else ""
    concepts = [term for term in case["expected_terms"] if term.lower() in text]
    hits += int(hit)
    concept_hits += int(bool(concepts))
    if top:
        scores.append(top.score)
    print(f"{case['id']}: {'PASS' if hit else 'ABSTAIN'} | expected concept {'hit' if concepts else 'miss'} | {retrieved}")
print(f"\nEvidence coverage: {hits}/{len(cases)} ({hits / len(cases):.1%})")
print(f"Expected-concept presence in top answer: {concept_hits}/{len(cases)} ({concept_hits / len(cases):.1%})")
print(f"Mean top similarity: {sum(scores) / len(scores):.3f}" if scores else "Mean top similarity: n/a")
print("These are retrieval diagnostics, not a human assessment of generated-answer correctness.")
