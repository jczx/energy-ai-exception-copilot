SAMPLE_CASES: list[dict[str, object]] = [
    {
        "id": "CASE-001",
        "label": "Billing issue",
        "expected_category": "billing_issue",
        "expected_human_review": True,
        "text": (
            "Guten Tag, meine Rechnung ist fuer Februar zu hoch. "
            "Kundennummer 471109. Bitte pruefen Sie die Abrechnung und den Abschlag."
        ),
    },
    {
        "id": "CASE-002",
        "label": "Meter reading",
        "expected_category": "meter_reading",
        "expected_human_review": False,
        "text": (
            "Hallo, ich moechte meinen Zaehlerstand nachreichen. "
            "Kundennummer 552210, Zaehlernummer ABX-7781, Zaehlerstand 4832 am 17.03.2026."
        ),
    },
    {
        "id": "CASE-003",
        "label": "Move",
        "expected_category": "move",
        "expected_human_review": True,
        "text": (
            "Ich ziehe zum 01.05.2026 aus meiner Wohnung aus. "
            "Meine Kundennummer ist 880731."
        ),
    },
    {
        "id": "CASE-004",
        "label": "Tariff change",
        "expected_category": "tariff_change",
        "expected_human_review": False,
        "text": (
            "Ich moechte gerne in einen guenstigeren Tarif wechseln. "
            "Meine Kundennummer lautet 117630."
        ),
    },
    {
        "id": "CASE-005",
        "label": "Payment plan",
        "expected_category": "payment_plan",
        "expected_human_review": True,
        "text": (
            "Wegen einer schwierigen Situation kann ich die Nachzahlung aktuell nicht komplett leisten. "
            "Kundennummer 664201. Ist eine Ratenzahlung moeglich?"
        ),
    },
    {
        "id": "CASE-006",
        "label": "Unknown / portal issue",
        "expected_category": "unknown",
        "expected_human_review": True,
        "text": (
            "Guten Tag, ich kann mich nicht in das Kundenportal einloggen "
            "und brauche Hilfe beim Passwort."
        ),
    },
]
