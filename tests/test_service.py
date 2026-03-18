from __future__ import annotations

import unittest

from energy_exception_copilot import analyze_case, evaluate_sample_cases


class ServiceTests(unittest.TestCase):
    def test_billing_issue_is_classified(self) -> None:
        result = analyze_case(
            "Meine Rechnung ist zu hoch. Kundennummer 123456. Bitte pruefen Sie die Abrechnung."
        )
        self.assertEqual(result.category, "billing_issue")
        self.assertTrue(result.human_review_required)
        self.assertIn("financial_adjustment_case", result.risk_flags)
        self.assertEqual(result.extracted_fields["customer_number"], "123456")

    def test_meter_reading_extracts_fields(self) -> None:
        result = analyze_case(
            "Kundennummer 998877, Zaehlernummer ZX-44, Zaehlerstand 9876 am 14.03.2026."
        )
        self.assertEqual(result.category, "meter_reading")
        self.assertFalse(result.human_review_required)
        self.assertEqual(result.priority, "normal")
        self.assertEqual(result.extracted_fields["meter_number"], "ZX-44")
        self.assertEqual(result.missing_information, [])

    def test_move_missing_information_is_flagged(self) -> None:
        result = analyze_case("Ich ziehe zum 01.05.2026 um und brauche Hilfe beim Umzug.")
        self.assertEqual(result.category, "move")
        self.assertIn("customer_number", result.missing_information)
        self.assertTrue(result.human_review_required)
        self.assertIn("missing_mandatory_information", result.risk_flags)

    def test_empty_message_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            analyze_case("   ")

    def test_example_evaluation_produces_metrics(self) -> None:
        evaluation = evaluate_sample_cases()
        self.assertEqual(evaluation["total_cases"], 6)
        self.assertGreaterEqual(evaluation["category_accuracy"], 0.8)
        self.assertGreaterEqual(evaluation["human_review_accuracy"], 0.8)


if __name__ == "__main__":
    unittest.main()
