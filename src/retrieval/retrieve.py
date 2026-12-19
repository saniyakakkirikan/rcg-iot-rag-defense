import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

# The main project folder (two levels above this file)
REPO_ROOT = Path(__file__).resolve().parents[2]
KB_DIR = REPO_ROOT / "data" / "kb"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

_model = None
_cache = {}


def _get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def _load(dataset):
    """Read the KB and paraphrase files for a dataset and build its search index (once)."""
    if dataset not in _cache:
        files = [KB_DIR / f"kb_{dataset}.jsonl"]
        files += sorted(KB_DIR.glob(f"paraphrases_{dataset}_*.jsonl"))
        docs = []
        for path in files:
            with open(path, encoding="utf-8-sig") as f:
                docs += [json.loads(line) for line in f if line.strip()]
        vectors = _get_model().encode(
            [d["description"] for d in docs], normalize_embeddings=True
        ).astype("float32")
        index = faiss.IndexFlatIP(vectors.shape[1])  # cosine similarity
        index.add(vectors)
        _cache[dataset] = (index, docs)
    return _cache[dataset]


def retrieve(predicted_label, dataset="ciciot2023", k=3):
    """Return the k KB entries closest to the predicted class, with scores."""
    index, docs = _load(dataset)
    k = min(k, len(docs))
    words = predicted_label.replace("_", " ").replace("-", " ")
    query = words
    q = _get_model().encode([query], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(q, k)
    return [{**docs[i], "score": float(s)} for i, s in zip(ids[0], scores[0])]


if __name__ == "__main__":
    # Self-test: for every class, does the top result belong to that class?
    import sys

    dataset = sys.argv[1] if len(sys.argv) > 1 else "ciciot2023"
    _, docs = _load(dataset)
    labels = sorted({d["label"] for d in docs})
    wrong = []
    in_top3 = 0
    for label in labels:
        results = retrieve(label, dataset, k=3)
        if label in [r["label"] for r in results]:
            in_top3 += 1
        if results[0]["label"] != label:
            wrong.append((label, results[0]["label"], round(results[0]["score"], 3)))
    print(f"{dataset}: {len(labels) - len(wrong)} of {len(labels)} first, {in_top3} of {len(labels)} in top 3")
    for asked, got, score in wrong:
        print(f"  WRONG: asked for {asked}, got {got} (score {score})")