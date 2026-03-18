from dataclasses import asdict, dataclass, field


@dataclass(slots=True)
class RecommendedAction:
    code: str
    title: str
    rationale: str
    escalate: bool


@dataclass(slots=True)
class PipelineResult:
    category: str
    confidence: float
    extracted_fields: dict[str, str]
    recommended_action: RecommendedAction
    summary: str
    draft_response: str
    business_process: str = "customer_service_meter_to_cash"
    human_review_required: bool = True
    risk_flags: list[str] = field(default_factory=list)
    missing_information: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)
