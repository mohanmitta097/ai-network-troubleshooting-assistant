
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class RunbookRetriever:
    """Search Markdown runbooks using TF-IDF similarity."""
    def __init__(self, runbook_dir):
        self.runbook_dir = Path(runbook_dir)
        self.documents = []
        for path in sorted(self.runbook_dir.glob("*.md")):
            self.documents.append({
                "title": path.stem.replace("_", " ").title(),
                "source": path.name,
                "content": path.read_text(encoding="utf-8")
            })
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(
            [d["content"] for d in self.documents]
        ) if self.documents else None

    def search(self, query, top_k=3):
        if not query.strip() or self.matrix is None:
            return []
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).flatten()
        ranked = scores.argsort()[::-1][:top_k]
        results = []
        for i in ranked:
            if scores[i] > 0:
                item = dict(self.documents[i])
                item["score"] = float(scores[i])
                results.append(item)
        return results
