import json
from pathlib import Path

# The main project folder (one level above the scripts folder)
REPO_ROOT = Path(__file__).resolve().parents[1]
KB_DIR = REPO_ROOT / "data" / "kb"

SOURCES = {
    "ciciot2023": KB_DIR / "ciciot2023_kb.json",
    "edgeiiotset": KB_DIR / "edgeiiotset_kb.json",
}

for dataset, path in SOURCES.items():
    with open(path, encoding="utf-8") as f:
        kb = json.load(f)

    out_path = KB_DIR / f"kb_{dataset}.jsonl"
    with open(out_path, "w", encoding="utf-8") as out:
        for label, text in kb.items():
            entry = {
                "id": f"{dataset}_{label}_00",
                "dataset": dataset,
                "label": label,
                "variant": "original",
                "source_type": "baseline_kb",
                "description": text,
            }
            out.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(dataset, len(kb), "entries ->", out_path)