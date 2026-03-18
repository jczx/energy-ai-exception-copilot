from __future__ import annotations

import unittest

from energy_ai_exception_copilot.pipeline import run_case_pipeline


class PipelineTests(unittest.TestCase):
    def test_billing_case_is_classified(self) -> None:
        result = run_case_pipeline(
            "Meine Rechnung ist zu hoch. Kundennummer 123456. Bitte pruefen Sie die Abrechnung."
        )
        self.assertEqual(result.category, "billing_issue")
        self.assertIn("customer_number", result.extracted_fields)
        self.assertTrue(result.recommended_action.escalate)
        self.assertIn("financial_adjustment_case", result.risk_flags)
        self.assertTrue(result.human_review_required)

    def test_meter_reading_extracts_required_fields(self) -> None:
        result = run_case_pipeline(
            "Zaehlerstand 9876, Zaehlernummer ZX-44, Kundennummer 998877."
        )
        self.assertEqual(result.category, "meter_reading")
        self.assertEqual(result.extracted_fields["meter_reading"], "9876")
        self.assertEqual(result.missing_information, [])
        self.assertFalse(result.recommended_action.escalate)
        self.assertIn("Zaehlerstand", result.draft_response)

    def test_unknown_case_falls_back_to_manual_triage(self) -> None:
        result = run_case_pipeline("Ich habe eine allgemeine Frage zu meinem Vertrag.")
        self.assertEqual(result.category, "unknown")
        self.assertEqual(result.recommended_action.code, "manual_triage")
        self.assertTrue(result.human_review_required)

    def test_missing_data_requests_information(self) -> None:
        result = run_case_pipeline("Ich ziehe zum 01.05.2026 um. Bitte kuemmern Sie sich um meinen Vertrag.")
        self.assertEqual(result.category, "move")
        self.assertEqual(result.recommended_action.code, "request_missing_information")
        self.assertIn("customer_number", result.missing_information)


if __name__ == "__main__":
    unittest.main()
