"""Independent educational example; no Pascoal Data core code or data."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = ("family", "material", "standard", "size")


def classify(row):
    """Return an auditable triage suggestion, never a registration approval."""
    missing = [field for field in REQUIRED if not row.get(field, "").strip()]
    conflicts = []
    if row.get("family") == "VALVE" and row.get("size") and not row.get("pressure_class"):
        missing.append("pressure_class")
    if row.get("family") == "PIPE" and row.get("pressure_class"):
        conflicts.append("pressure_class_not_applicable_to_demo_pipe")
    reason_codes = [f"missing:{field}" for field in missing] + [
        f"review:{field}" for field in conflicts
    ]
    return {
        "id": row["id"],
        "triage": "REVIEW" if reason_codes else "READY_FOR_SPECIALIST",
        "evidence": reason_codes,
    }


def evaluate(rows):
    """Compare a toy baseline (any description => ready) with evidence triage."""
    outcomes = []
    for row in rows:
        result = classify(row)
        baseline = "READY_FOR_SPECIALIST" if row["description"].strip() else "REVIEW"
        outcomes.append({**result, "baseline": baseline, "expected": row["expected"]})
    total = len(outcomes)
    if not total:
        raise ValueError("Evaluation dataset must not be empty")
    def count_false_ready(key):
        return sum(item[key] == "READY_FOR_SPECIALIST" and item["expected"] == "REVIEW"
                   for item in outcomes)
    return {
        "dataset": "handcrafted_synthetic_fixture",
        "n": total,
        "baseline_correct": sum(item["baseline"] == item["expected"] for item in outcomes),
        "evidence_correct": sum(item["triage"] == item["expected"] for item in outcomes),
        "baseline_false_ready": count_false_ready("baseline"),
        "evidence_false_ready": count_false_ready("triage"),
        "outcomes": outcomes,
    }


def main():
    with (ROOT / "materials.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    print(json.dumps(evaluate(rows), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
