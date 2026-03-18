from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass(slots=True)
class CaseAnalysisResult:
    category: str
    confidence: float
    priority: str
    service_route: str
    recommended_action: str
    response_draft: str
    human_review_required: bool
    extracted_fields: dict[str, str]
    missing_information: list[str] = field(default_factory=list)
    risk_flags: list[str] = field(default_factory=list)
    summary: str = ""

    def to_dict(self) -> dict:
        return asdict(self)
