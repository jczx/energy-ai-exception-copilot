# Energy AI Exception Copilot

Python-first MVP for an AI-assisted utility customer service workflow. The project is designed as a showcase for consulting roles that combine process optimization, applied AI, business-case thinking, and solution delivery.

## MVP Goal

Build a narrow but credible vertical slice for German energy supplier customer cases:

- intake of a customer ticket or email
- classification into a business process category
- extraction of key facts from the case text
- recommendation of the next operational action
- escalation flag for risky or incomplete cases
- first-draft customer response generation
- business-facing summary that can be demonstrated in interviews

## Working Scenario

The MVP simulates a service-triage copilot for an energy supplier. It supports common `meter-to-cash` customer exceptions that usually require repetitive manual triage but still have operational and compliance sensitivity.

Covered case types:

- `billing_issue`
- `meter_reading`
- `move`
- `tariff_change`
- `payment_plan`
- `unknown`

## Repository Layout

```text
.
|-- app/
|   `-- streamlit_app.py
|-- data/
|   `-- sample_cases.json
|-- docs/
|   |-- architecture.md
|   |-- business_case.md
|   |-- mvp_scope.md
|   `-- roadmap.md
|-- src/
|   `-- energy_ai_exception_copilot/
|       |-- __init__.py
|       |-- models.py
|       |-- pipeline.py
|       |-- rules.py
|       `-- sample_cases.py
|-- tests/
|   `-- test_pipeline.py
`-- pyproject.toml
```

## Quick Start

Create a virtual environment and install the project:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .[app,dev]
```

Run the Streamlit demo:

```powershell
streamlit run app/streamlit_app.py
```

Run tests:

```powershell
python -m unittest discover -s tests -v
```

## Current Status

This repository currently contains a deterministic MVP pipeline with:

- German utility case classification
- field extraction for common service attributes
- transparent rule-based action selection
- escalation and risk flags
- first-draft German customer response generation
- a minimal Streamlit demo and baseline tests

The next implementation steps are:

1. Expand the synthetic dataset with more edge cases and noise.
2. Add batch evaluation with precision and recall by case type.
3. Introduce an LLM-backed extraction and drafting layer behind a deterministic fallback.
4. Add KPI tracking and a stronger business-facing dashboard.
5. Prepare a short demo deck and architecture slide for interviews.
