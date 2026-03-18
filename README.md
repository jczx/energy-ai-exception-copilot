# Energy Exception Copilot

This project is a Python and Streamlit showcase for triaging customer service exceptions for an energy supplier.

## Current Scope

The current showcase does the following:

- classifies a customer message into a case type
- extracts a small set of structured service fields
- detects missing mandatory information
- recommends the next service action
- flags whether a human should review the case
- creates a service route and priority signal
- generates a first response draft
- evaluates the prototype against labeled sample cases
- returns a typed structured result for app and test usage

## Run

From the repository root:

```powershell
uv venv
.\.venv\Scripts\Activate.ps1
uv pip install -e .
streamlit run app.py
```

Run tests:

```powershell
$env:PYTHONPATH="src"
python -m unittest discover -s tests -v
```

## Showcase Elements

- live triage demo in Streamlit
- labeled sample-case evaluation
- business-case framing
- architecture narrative
- demo script for interviews

## Current Case Types

- `billing_issue`
- `meter_reading`
- `move`
- `tariff_change`
- `payment_plan`
- `unknown`

## Repository Layout

```text
.
|-- app.py
|-- docs/
|   |-- architecture.md
|   |-- business_case.md
|   `-- demo_script.md
|-- pyproject.toml
|-- src/
|   `-- energy_exception_copilot/
|       |-- __init__.py
|       |-- evaluation.py
|       |-- examples.py
|       |-- models.py
|       `-- service.py
`-- tests/
    `-- test_service.py
```
