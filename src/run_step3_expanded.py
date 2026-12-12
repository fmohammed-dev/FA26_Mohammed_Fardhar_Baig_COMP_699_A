"""Evaluate frozen expanded inputs without changing development weights."""
import csv
import hashlib
import json
from pathlib import Path
from career_methods import components, structured_score, ordered, validate_inputs, precision_at_k, ndcg_at_k

ROOT = Path(__file__).resolve().parents[1]

def evaluate(folder, protocol):
    manifest = json.loads((folder / "manifest.json").read_text())
    inputs = []
    for name in ("profiles.json", "opportunities.json", "relevance.json"):
        raw = (folder / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != manifest["sha256"][name]:
            raise ValueError("Frozen input changed: " + name)
        inputs.append(json.loads(raw))
    profiles, opportunities, labels = inputs
    validate_inputs(*inputs)
    grades = {(x["student_id"], x["opportunity_id"]): x["grade"] for x in labels}
    rows = []
    for p in profiles:
        candidates = []
        for o in opportunities:
            parts = components(p, o)
            candidates.append({"opportunity_id": o["opportunity_id"],
                               "skill_only": parts["skill_coverage"],
                               "structured": structured_score(parts, protocol)})
        for method in ("skill_only", "structured"):
            ranked = ordered(candidates, method)
            g = [grades[p["student_id"], x["opportunity_id"]] for x in ranked]
            for k in (1, 3, 5):
                relevant = sum(x >= 1 for x in g)
                rows.append({"student_id": p["student_id"], "method": method, "k": k,
                             "precision": precision_at_k(g, k),
                             "recall": sum(x >= 1 for x in g[:k]) / relevant if relevant else 0,
                             "ndcg": ndcg_at_k(g, k),
                             "top_ids": ";".join(x["opportunity_id"] for x in ranked[:k]),
                             "top_grades": ";".join(map(str, g[:k]))})
    return rows

def main():
    protocol = json.loads((ROOT / "src/protocol.json").read_text())
    if tuple(protocol[k] for k in ("skill_weight", "field_weight", "preference_weight")) != (0.6, 0.25, 0.15):
        raise ValueError("Unexpected frozen weights")
    rows = evaluate(ROOT / "data/step_3_expanded", protocol)
    output = ROOT / "results/step_3_expanded"
    output.mkdir(parents=True, exist_ok=True)
    with (output / "python_metrics.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    main()
