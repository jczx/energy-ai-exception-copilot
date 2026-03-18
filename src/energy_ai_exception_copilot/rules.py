from __future__ import annotations

from .models import RecommendedAction


ACTION_CATALOG: dict[str, RecommendedAction] = {
    "billing_issue_review": RecommendedAction(
        code="billing_issue_review",
        title="Invoice issue review",
        rationale="Billing disputes should be verified against invoice period, meter data, and customer account details.",
        escalate=True,
    ),
    "meter_reading_update": RecommendedAction(
        code="meter_reading_update",
        title="Validate and update meter reading",
        rationale="A corrected meter reading can often be processed after checking meter identifier, reading value, and reading date.",
        escalate=False,
    ),
    "move_request_clarification": RecommendedAction(
        code="move_request_clarification",
        title="Clarify move-in or move-out request",
        rationale="Move requests require dates, address data, and contract details before processing.",
        escalate=True,
    ),
    "tariff_change_check": RecommendedAction(
        code="tariff_change_check",
        title="Check tariff change eligibility",
        rationale="Tariff changes should be validated against current contract terms and product rules.",
        escalate=False,
    ),
    "payment_plan_review": RecommendedAction(
        code="payment_plan_review",
        title="Review payment arrangement",
        rationale="Payment-plan requests should be reviewed against outstanding balance, hardship indicators, and policy.",
        escalate=True,
    ),
    "manual_triage": RecommendedAction(
        code="manual_triage",
        title="Manual triage",
        rationale="The request is incomplete or ambiguous and should be reviewed by an agent.",
        escalate=True,
    ),
    "request_missing_information": RecommendedAction(
        code="request_missing_information",
        title="Request missing information",
        rationale="The case appears routable, but mandatory information is missing and should be requested from the customer.",
        escalate=False,
    ),
}


def recommended_action_for(category: str, missing_information: list[str]) -> RecommendedAction:
    if category == "billing_issue":
        if missing_information:
            return ACTION_CATALOG["request_missing_information"]
        return ACTION_CATALOG["billing_issue_review"]
    if category == "meter_reading":
        if missing_information:
            return ACTION_CATALOG["request_missing_information"]
        return ACTION_CATALOG["meter_reading_update"]
    if category == "move":
        if missing_information:
            return ACTION_CATALOG["request_missing_information"]
        return ACTION_CATALOG["move_request_clarification"]
    if category == "tariff_change":
        if missing_information:
            return ACTION_CATALOG["request_missing_information"]
        return ACTION_CATALOG["tariff_change_check"]
    if category == "payment_plan":
        if missing_information:
            return ACTION_CATALOG["request_missing_information"]
        return ACTION_CATALOG["payment_plan_review"]
    return ACTION_CATALOG["manual_triage"]
