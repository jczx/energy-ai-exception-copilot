from __future__ import annotations

import json
from pathlib import Path


def load_sample_cases() -> list[dict[str, str]]:
    data_path = Path(__file__).resolve().parents[2] / "data" / "sample_cases.json"
    with data_path.open("r", encoding="utf-8") as handle:
        return json.load(handle)

