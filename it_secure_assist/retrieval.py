"""Small, explainable TF-IDF retrieval baseline for the IT security corpus."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class Retrieved:
    item: dict[str, Any]
    score: float


class KnowledgeBase:
    def __init__(self, path: str | Path, threshold: float = 0.055):
        self.path = Path(path)
        self.items = [json.loads(line) for line in self.path.read_text().splitlines() if line.strip()]
        if not self.items:
            raise ValueError(f"No knowledge entries found in {self.path}")
        self.threshold = threshold
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        documents = [f"{x['topic']} {x.get('keywords', '')} {x['question']} {x['answer']}" for x in self.items]
        self.matrix = self.vectorizer.fit_transform(documents)

    def search(self, query: str, limit: int = 3) -> list[Retrieved]:
        query = query.strip()
        if not query:
            return []
        scores = cosine_similarity(self.vectorizer.transform([query]), self.matrix).ravel()
        indexes = scores.argsort()[::-1][:limit]
        return [Retrieved(self.items[i], float(scores[i])) for i in indexes if scores[i] > 0]

    def answer(self, query: str) -> dict[str, Any]:
        matches = self.search(query)
        if not matches or matches[0].score < self.threshold:
            return {
                "answer": "I could not find enough supporting information in this IT security knowledge base. Try asking about a specific topic such as MFA, phishing, application security, incident response, or NIST CSF 2.0.",
                "sources": [],
                "confidence": matches[0].score if matches else 0.0,
                "abstained": True,
            }
        top = matches[:2]
        body = "\n\n".join(m.item["answer"] for m in top)
        return {
            "answer": body,
            "sources": [{"title": m.item["source_title"], "url": m.item["source_url"]} for m in top],
            "confidence": top[0].score,
            "abstained": False,
        }
