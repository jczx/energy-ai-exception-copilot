# Architecture

## Flow

1. Customer message intake
2. Text normalization
3. Case classification
4. Structured field extraction
5. Missing-information detection
6. Risk-flag generation
7. Recommended action and routing
8. Human-review decision
9. Response draft generation
10. Evaluation and KPI reporting

## Components

- `app.py`
  Streamlit showcase interface
- `service.py`
  Deterministic triage service layer
- `models.py`
  Typed result contract
- `examples.py`
  Labeled showcase examples
- `evaluation.py`
  Sample-case evaluation metrics

