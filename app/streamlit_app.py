from __future__ import annotations

import json
from pathlib import Path

import streamlit as st

from energy_ai_exception_copilot.pipeline import run_case_pipeline
from energy_ai_exception_copilot.sample_cases import load_sample_cases


st.set_page_config(page_title="Energy AI Exception Copilot", page_icon=":zap:", layout="wide")

st.title("Energy AI Exception Copilot")
st.caption("Python MVP for AI-assisted utility customer case triage")

samples = load_sample_cases()
sample_labels = [f"{case['id']} | {case['expected_category']}" for case in samples]
selected_label = st.sidebar.selectbox("Sample case", sample_labels, index=0)
selected_case = next(case for case in samples if selected_label.startswith(case["id"]))

default_text = selected_case["text"]
case_text = st.text_area("Customer case", value=default_text, height=240)

if st.button("Run pipeline", type="primary"):
    result = run_case_pipeline(case_text)

    metrics = st.columns(4)
    metrics[0].metric("Category", result.category)
    metrics[1].metric("Confidence", f"{result.confidence:.2f}")
    metrics[2].metric("Human Review", "Yes" if result.human_review_required else "No")
    metrics[3].metric("Missing Fields", str(len(result.missing_information)))

    left, right = st.columns(2)

    with left:
        st.subheader("Decision")
        st.write(f"Business process: `{result.business_process}`")
        st.write(f"Escalate: `{result.recommended_action.escalate}`")
        st.write(result.recommended_action.title)
        st.caption(result.recommended_action.rationale)
        if result.risk_flags:
            st.write("Risk flags:")
            for flag in result.risk_flags:
                st.write(f"- `{flag}`")

    with right:
        st.subheader("Structured Output")
        st.json(result.to_dict())

    st.subheader("Summary")
    st.code(result.summary, language="text")

    st.subheader("Draft Customer Response")
    st.code(result.draft_response, language="text")

st.sidebar.markdown("### Data")
st.sidebar.caption(f"Loaded {len(samples)} synthetic sample cases from `{Path('data/sample_cases.json')}`")
