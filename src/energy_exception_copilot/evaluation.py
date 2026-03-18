from __future__ import annotations

from .examples import SAMPLE_CASES
from .service import analyze_case


def evaluate_sample_cases() -> dict[str, object]:
    rows: list[dict[str, object]] = []
    correct_category = 0
    correct_human_review = 0

    for case in SAMPLE_CASES:
        result = analyze_case(case["text"])
        category_match = result.category == case["expected_category"]
        human_review_match = result.human_review_required == case["expected_human_review"]

        if category_match:
            correct_category += 1
        if human_review_match:
            correct_human_review += 1

        rows.append(
            {
                "id": case["id"],
                "label": case["label"],
                "expected_category": case["expected_category"],
                "predicted_category": result.category,
                "category_match": category_match,
                "expected_human_review": case["expected_human_review"],
                "predicted_human_review": result.human_review_required,
                "human_review_match": human_review_match,
                "confidence": result.confidence,
            }
        )

    total_cases = len(SAMPLE_CASES)
    category_accuracy = round(correct_category / total_cases, 2) if total_cases else 0.0
    human_review_accuracy = round(correct_human_review / total_cases, 2) if total_cases else 0.0
    review_rate = round(
        sum(1 for row in rows if row["predicted_human_review"]) / total_cases,
        2,
    ) if total_cases else 0.0

    return {
        "total_cases": total_cases,
        "category_accuracy": category_accuracy,
        "human_review_accuracy": human_review_accuracy,
        "review_rate": review_rate,
        "rows": rows,
    }

