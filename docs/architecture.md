# Architecture

## Logical Flow

1. Customer message intake
2. Text normalization
3. Case classification
4. Structured field extraction
5. Rule-based completeness and risk checks
6. Recommended action selection
7. Draft customer response generation
8. UI presentation and evaluation

## Python Components

- `pipeline.py`
  Core orchestration logic
- `rules.py`
  Transparent action selection
- `models.py`
  Structured result contract
- `sample_cases.py`
  Synthetic dataset loading
- `streamlit_app.py`
  Demo interface

## Future Extension Path

- replace deterministic classification with hybrid AI-assisted classification
- add retrieval over process documentation and service rules
- capture analyst feedback and use it for evaluation
- persist case outcomes and KPI snapshots in DuckDB

