import csv
import unittest
from pathlib import Path

from demo.triage import classify, evaluate


class TriageTests(unittest.TestCase):
    def test_incomplete_valve_requires_review(self):
        result = classify({"id": "test", "family": "VALVE", "material": "steel",
                           "standard": "example-standard", "size": "2 in"})
        self.assertEqual(result["triage"], "REVIEW")
        self.assertIn("missing:pressure_class", result["evidence"])

    def test_complete_record_never_gets_automatic_approval(self):
        result = classify({"id": "test", "family": "BOLT", "material": "steel",
                           "standard": "example-standard", "size": "M12"})
        self.assertEqual(result["triage"], "READY_FOR_SPECIALIST")

    def test_fixture_comparison(self):
        path = Path(__file__).resolve().parents[1] / "demo" / "materials.csv"
        with path.open(encoding="utf-8", newline="") as f:
            report = evaluate(list(csv.DictReader(f)))
        self.assertEqual(report["n"], 8)
        self.assertEqual(report["evidence_correct"], 8)
        self.assertEqual(report["baseline_correct"], 3)
        self.assertEqual(report["baseline_false_ready"], 5)
        self.assertEqual(report["evidence_false_ready"], 0)

    def test_empty_evaluation_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate([])
