from __future__ import annotations

import re

from .models import PipelineResult
from .rules import recommended_action_for


CATEGORY_KEYWORDS: dict[str, tuple[str, ...]] = {
    "billing_issue": (
        "rechnung",
        "abrechnung",
        "zu hoch",
        "falsch berechnet",
        "nachzahlung",
        "abschlag zu hoch",
        "verbrauch passt nicht",
    ),
    "meter_reading": (
        "zählerstand",
        "zaehlerstand",
        "ablesung",
        "kwh",
        "zählernummer",
        "zaehlernummer",
        "stand melden",
    ),
    "move": (
        "umzug",
        "umziehen",
        "ziehe um",
        "ziehe zum",
        "einzug",
        "auszug",
        "wohnungsübergabe",
        "wohnungsuebergabe",
        "neue adresse",
    ),
    "tariff_change": (
        "tarif",
        "vertrag wechseln",
        "neuer tarif",
        "preisvergleich",
        "wechseln",
        "guenstiger",
    ),
    "payment_plan": (
        "ratenzahlung",
        "zahlung",
        "mahnung",
        "abschlag",
        "stundung",
        "nicht leisten",
        "offener betrag",
    ),
}


def _normalize(text: str) -> str:
    return text.casefold().replace("ß", "ss")


def classify_case(text: str) -> tuple[str, float]:
    normalized = _normalize(text)
    scores: dict[str, int] = {}

    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in normalized)
        if score:
            scores[category] = score

    if not scores:
        return "unknown", 0.25

    category, score = max(scores.items(), key=lambda item: item[1])
    confidence = min(0.55 + score * 0.15, 0.95)
    return category, round(confidence, 2)


def extract_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}

    patterns = {
        "customer_number": r"(?:kundennummer|vertragskonto)[:\s#-]*([A-Z0-9-]{5,})",
        "meter_number": r"(?:zählernummer|zaehlernummer)[:\s#-]*([A-Z0-9-]{4,})",
        "meter_reading": r"(?:zählerstand|zaehlerstand)[:\s-]*([0-9]{1,7})",
        "invoice_month": r"(?:rechnung|abrechnung)\s*(?:für|fuer)?\s*([A-Za-zäöüÄÖÜ]+)",
        "amount_eur": r"([0-9]{1,4}(?:[.,][0-9]{2})?)\s*€",
        "date": r"\b([0-3]?\d[./][0-1]?\d[./](?:20)?\d{2})\b",
    }

    for field_name, pattern in patterns.items():
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            fields[field_name] = match.group(1)

    return fields


def detect_missing_information(category: str, extracted_fields: dict[str, str]) -> list[str]:
    required_by_category = {
        "billing_issue": ["customer_number"],
        "meter_reading": ["meter_number", "meter_reading"],
        "move": ["customer_number", "date"],
        "tariff_change": ["customer_number"],
        "payment_plan": ["customer_number"],
    }

    required_fields = required_by_category.get(category, [])
    return [field for field in required_fields if field not in extracted_fields]


def build_summary(category: str, extracted_fields: dict[str, str], missing_information: list[str]) -> str:
    field_text = ", ".join(f"{key}={value}" for key, value in extracted_fields.items()) or "no structured fields extracted"
    missing_text = ", ".join(missing_information) if missing_information else "none"
    return f"Category={category}; extracted={field_text}; missing_information={missing_text}."


def build_risk_flags(category: str, confidence: float, missing_information: list[str], text: str) -> list[str]:
    flags: list[str] = []
    normalized = _normalize(text)

    if confidence < 0.6:
        flags.append("low_classification_confidence")
    if missing_information:
        flags.append("missing_mandatory_information")
    if category == "billing_issue":
        flags.append("financial_adjustment_case")
    if category == "payment_plan":
        flags.append("collection_or_hardship_sensitive")
    if "beschwerde" in normalized or "anwalt" in normalized:
        flags.append("sensitive_customer_language")

    return flags


def build_draft_response(category: str, missing_information: list[str], extracted_fields: dict[str, str]) -> str:
    customer_ref = extracted_fields.get("customer_number", "Ihre Kundennummer")

    if category == "meter_reading" and not missing_information:
        return (
            f"Vielen Dank fuer Ihre Nachricht. Wir haben Ihren Zaehlerstand fuer die weitere Bearbeitung vorgemerkt. "
            f"Die Angaben zu {customer_ref} werden nun geprueft und anschliessend im System aktualisiert."
        )
    if missing_information:
        missing_text = ", ".join(missing_information)
        return (
            "Vielen Dank fuer Ihre Nachricht. Fuer die weitere Bearbeitung benoetigen wir noch folgende Angaben: "
            f"{missing_text}. Sobald uns diese Informationen vorliegen, koennen wir Ihren Vorgang weiterbearbeiten."
        )
    if category == "billing_issue":
        return (
            "Vielen Dank fuer Ihren Hinweis zu Ihrer Rechnung. Wir haben den Vorgang zur inhaltlichen Pruefung aufgenommen "
            "und gleichen die Abrechnung nun mit den vorliegenden Verbrauchs- und Vertragsdaten ab."
        )
    if category == "move":
        return (
            "Vielen Dank fuer Ihre Nachricht zu Ihrem Umzug. Wir haben Ihren Vorgang aufgenommen und pruefen nun die "
            "naechsten Schritte fuer Einzug oder Auszug anhand Ihrer Angaben."
        )
    if category == "tariff_change":
        return (
            "Vielen Dank fuer Ihr Interesse an einem Tarifwechsel. Wir pruefen nun, welche Produktoptionen fuer Ihren "
            "Vertrag verfuegbar sind und melden uns mit den moeglichen naechsten Schritten."
        )
    if category == "payment_plan":
        return (
            "Vielen Dank fuer Ihre Nachricht. Wir haben Ihren Wunsch nach einer Zahlungsloesung aufgenommen und leiten "
            "den Vorgang zur Pruefung einer moeglichen Ratenzahlung weiter."
        )
    return (
        "Vielen Dank fuer Ihre Nachricht. Ihr Anliegen wurde aufgenommen und zur weiteren Pruefung an unser Serviceteam "
        "weitergeleitet."
    )


def run_case_pipeline(text: str) -> PipelineResult:
    category, confidence = classify_case(text)
    extracted_fields = extract_fields(text)
    missing_information = detect_missing_information(category, extracted_fields)
    action = recommended_action_for(category, missing_information)
    summary = build_summary(category, extracted_fields, missing_information)
    risk_flags = build_risk_flags(category, confidence, missing_information, text)
    draft_response = build_draft_response(category, missing_information, extracted_fields)
    human_review_required = action.escalate or bool(risk_flags) or category == "unknown"

    return PipelineResult(
        category=category,
        confidence=confidence,
        extracted_fields=extracted_fields,
        recommended_action=action,
        summary=summary,
        draft_response=draft_response,
        human_review_required=human_review_required,
        risk_flags=risk_flags,
        missing_information=missing_information,
    )
