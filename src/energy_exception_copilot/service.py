from __future__ import annotations

import re

from .models import CaseAnalysisResult


CATEGORY_KEYWORDS: dict[str, tuple[str, ...]] = {
    "billing_issue": ("rechnung", "abrechnung", "zu hoch", "nachzahlung", "abschlag"),
    "meter_reading": ("zaehlerstand", "zaehlernummer", "ablesung", "kwh"),
    "move": ("umzug", "umziehen", "einzug", "auszug", "neue adresse", "ziehe"),
    "tariff_change": ("tarif", "wechseln", "guenstiger", "vertrag"),
    "payment_plan": ("ratenzahlung", "mahnung", "zahlung", "stundung", "leisten"),
}

FIELD_PATTERNS: dict[str, str] = {
    "customer_number": r"(?:kundennummer|vertragskonto)(?:\s+ist|\s+lautet)?[:\s#-]*([A-Z0-9-]{5,})",
    "meter_number": r"(?:zaehlernummer)[:\s#-]*([A-Z0-9-]{4,})",
    "meter_reading": r"(?:zaehlerstand)[:\s-]*([0-9]{1,7})",
    "amount_eur": r"([0-9]{1,5}(?:[.,][0-9]{2})?)\s*(?:eur|euro)",
    "date": r"\b([0-3]?\d[./][0-1]?\d[./](?:20)?\d{2})\b",
}

REQUIRED_FIELDS: dict[str, tuple[str, ...]] = {
    "billing_issue": ("customer_number",),
    "meter_reading": ("customer_number", "meter_number", "meter_reading"),
    "move": ("customer_number", "date"),
    "tariff_change": ("customer_number",),
    "payment_plan": ("customer_number",),
}


def normalize(text: str) -> str:
    return text.casefold().replace("\u00df", "ss").strip()


def validate_text(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Customer message must not be empty.")
    if len(cleaned) > 5000:
        raise ValueError("Customer message is too long for this demo.")
    return cleaned


def classify_case(text: str) -> tuple[str, float]:
    normalized = normalize(text)
    scores: dict[str, int] = {}

    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in normalized)
        if score:
            scores[category] = score

    if not scores:
        return "unknown", 0.25

    category, score = max(scores.items(), key=lambda item: item[1])
    confidence = min(0.5 + score * 0.15, 0.95)
    return category, round(confidence, 2)


def extract_fields(text: str) -> dict[str, str]:
    extracted: dict[str, str] = {}
    for field_name, pattern in FIELD_PATTERNS.items():
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            extracted[field_name] = match.group(1)
    return extracted


def detect_missing_information(category: str, extracted_fields: dict[str, str]) -> list[str]:
    required = REQUIRED_FIELDS.get(category, ())
    return [field for field in required if field not in extracted_fields]


def recommend_action(category: str, missing_information: list[str]) -> str:
    if missing_information:
        return f"Request missing information: {', '.join(missing_information)}"
    if category == "billing_issue":
        return "Open invoice review workflow"
    if category == "meter_reading":
        return "Validate and update meter reading"
    if category == "move":
        return "Start move-in or move-out clarification"
    if category == "tariff_change":
        return "Check tariff change eligibility"
    if category == "payment_plan":
        return "Route to payment arrangement review"
    return "Send to manual triage"


def determine_priority(category: str, missing_information: list[str], risk_flags: list[str]) -> str:
    if category in {"billing_issue", "payment_plan"}:
        return "high"
    if missing_information or "low_classification_confidence" in risk_flags:
        return "medium"
    return "normal"


def determine_service_route(category: str) -> str:
    if category == "billing_issue":
        return "billing_operations"
    if category == "meter_reading":
        return "meter_data_management"
    if category == "move":
        return "move_in_move_out"
    if category == "tariff_change":
        return "retention_and_tariff_management"
    if category == "payment_plan":
        return "collections_and_payment_support"
    return "manual_service_triage"


def build_response_draft(category: str, missing_information: list[str], extracted_fields: dict[str, str]) -> str:
    customer_reference = extracted_fields.get("customer_number", "Ihre Kundennummer")

    if missing_information:
        return (
            "Vielen Dank fuer Ihre Nachricht. Fuer die weitere Bearbeitung benoetigen wir noch folgende Angaben: "
            f"{', '.join(missing_information)}. Sobald diese Informationen vorliegen, bearbeiten wir Ihren Vorgang weiter."
        )
    if category == "billing_issue":
        return (
            "Vielen Dank fuer Ihren Hinweis. Wir haben Ihre Rechnung fuer die weitere Pruefung aufgenommen "
            f"und ordnen den Vorgang unter {customer_reference} der Abrechnungspruefung zu."
        )
    if category == "meter_reading":
        return (
            "Vielen Dank fuer Ihre Nachricht. Ihr Zaehlerstand wurde fuer die weitere Verarbeitung vorgemerkt "
            f"und wird unter {customer_reference} geprueft."
        )
    if category == "move":
        return (
            "Vielen Dank fuer Ihre Nachricht zu Ihrem Umzug. Ihr Vorgang wurde aufgenommen "
            "und fuer die weitere Bearbeitung an das Umzugs-Team weitergeleitet."
        )
    if category == "tariff_change":
        return (
            "Vielen Dank fuer Ihr Interesse an einem Tarifwechsel. Wir pruefen die moeglichen Optionen "
            "fuer Ihren bestehenden Vertrag und melden uns mit den naechsten Schritten."
        )
    if category == "payment_plan":
        return (
            "Vielen Dank fuer Ihre Nachricht. Wir haben Ihren Wunsch nach einer Zahlungsregelung aufgenommen "
            "und leiten den Vorgang zur Pruefung einer moeglichen Ratenzahlung weiter."
        )
    return (
        "Vielen Dank fuer Ihre Nachricht. Ihr Anliegen wurde aufgenommen "
        "und zur manuellen Pruefung an unser Service-Team weitergeleitet."
    )


def build_risk_flags(category: str, confidence: float, missing_information: list[str], text: str) -> list[str]:
    normalized = normalize(text)
    flags: list[str] = []

    if confidence < 0.7:
        flags.append("low_classification_confidence")
    if missing_information:
        flags.append("missing_mandatory_information")
    if category == "billing_issue":
        flags.append("financial_adjustment_case")
    if category == "payment_plan":
        flags.append("payment_hardship_case")
    if "beschwerde" in normalized or "anwalt" in normalized:
        flags.append("sensitive_customer_language")

    return flags


def needs_human_review(category: str, confidence: float, missing_information: list[str]) -> bool:
    if category == "unknown":
        return True
    if confidence < 0.7:
        return True
    if missing_information:
        return True
    if category in {"billing_issue", "payment_plan"}:
        return True
    return False


def build_summary(category: str, confidence: float, action: str, missing_information: list[str]) -> str:
    missing = ", ".join(missing_information) if missing_information else "none"
    return (
        f"Category={category}; confidence={confidence}; "
        f"recommended_action={action}; missing_information={missing}."
    )


def analyze_case(text: str) -> CaseAnalysisResult:
    validated_text = validate_text(text)
    category, confidence = classify_case(validated_text)
    extracted_fields = extract_fields(validated_text)
    missing_information = detect_missing_information(category, extracted_fields)
    recommended_action = recommend_action(category, missing_information)
    risk_flags = build_risk_flags(category, confidence, missing_information, validated_text)
    priority = determine_priority(category, missing_information, risk_flags)
    service_route = determine_service_route(category)
    response_draft = build_response_draft(category, missing_information, extracted_fields)
    human_review_required = needs_human_review(category, confidence, missing_information)
    summary = build_summary(category, confidence, recommended_action, missing_information)

    return CaseAnalysisResult(
        category=category,
        confidence=confidence,
        priority=priority,
        service_route=service_route,
        recommended_action=recommended_action,
        response_draft=response_draft,
        human_review_required=human_review_required,
        extracted_fields=extracted_fields,
        missing_information=missing_information,
        risk_flags=risk_flags,
        summary=summary,
    )
