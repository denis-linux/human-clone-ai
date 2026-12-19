"""Minimal evidence-aware specialist routing adapter; no identity impersonation."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def normalize(text):
    return set(re.findall(r"[^\W_]+", text.casefold()))

def select(question, registry):
    words = normalize(question)
    hits = []
    for expert in registry:
        matched = sorted({term for term in expert["keywords"]
                          if normalize(term) and normalize(term) <= words})
        if matched:
            hits.append({"expert_id": expert["id"], "matches": matched,
                         "score": len(matched), "scope": expert["scope"],
                         "evidence": expert["evidence"], "status": expert["status"]})
    hits.sort(key=lambda hit: (-hit["score"], hit["expert_id"]))
    if not hits:
        return {"decision": "abstain", "candidates": []}
    best = [hit for hit in hits if hit["score"] == hits[0]["score"]]
    return {"decision": "selected" if len(best) == 1 else "ambiguous",
            "candidates": best}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--registry", type=Path, default=ROOT / "experts.json")
    args = parser.parse_args()
    registry = json.loads(args.registry.read_text(encoding="utf-8"))
    print(json.dumps(select(args.question, registry), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
