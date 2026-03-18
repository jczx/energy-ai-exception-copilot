import streamlit as st

from energy_exception_copilot import analyze_case, evaluate_sample_cases
from energy_exception_copilot.examples import SAMPLE_CASES


st.set_page_config(page_title="Energy Exception Copilot", page_icon=":zap:", layout="wide")

st.markdown(
    """
    <style>
    .block-container {padding-top: 2rem; padding-bottom: 2rem;}
    .hero {
        padding: 1.2rem 1.4rem;
        border-radius: 18px;
        background: linear-gradient(135deg, #fff6df 0%, #e6f2ff 100%);
        border: 1px solid #d9e7f5;
        margin-bottom: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1 style="margin:0;">Energy Exception Copilot</h1>
        <p style="margin:0.5rem 0 0 0;">Showcase prototype for AI-assisted utility customer service triage.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_demo, tab_eval, tab_business, tab_arch = st.tabs(
    ["Live Demo", "Evaluation", "Business Case", "Architecture"]
)

with tab_demo:
    sample_label = st.sidebar.selectbox(
        "Example message",
        options=[case["label"] for case in SAMPLE_CASES],
        index=0,
    )
    selected_case = next(case for case in SAMPLE_CASES if case["label"] == sample_label)

    case_text = st.text_area("Customer message", value=selected_case["text"], height=220)

    if st.button("Analyze case", type="primary"):
        try:
            result = analyze_case(case_text)
        except ValueError as exc:
            st.error(str(exc))
        else:
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Category", result.category)
            col2.metric("Confidence", f"{result.confidence:.2f}")
            col3.metric("Priority", result.priority.upper())
            col4.metric("Human Review", "Yes" if result.human_review_required else "No")

            left, right = st.columns(2)

            with left:
                st.subheader("Decision")
                st.write(f"Service route: `{result.service_route}`")
                st.write(result.recommended_action)

                st.subheader("Missing Information")
                if result.missing_information:
                    for field_name in result.missing_information:
                        st.write(f"- `{field_name}`")
                else:
                    st.write("None")

                st.subheader("Risk Flags")
                if result.risk_flags:
                    for flag in result.risk_flags:
                        st.write(f"- `{flag}`")
                else:
                    st.write("None")

            with right:
                st.subheader("Structured Result")
                st.json(result.to_dict())

            st.subheader("Response Draft")
            st.code(result.response_draft, language="text")

            st.subheader("Summary")
            st.code(result.summary, language="text")

with tab_eval:
    evaluation = evaluate_sample_cases()
    eval_col1, eval_col2, eval_col3, eval_col4 = st.columns(4)
    eval_col1.metric("Sample Cases", str(evaluation["total_cases"]))
    eval_col2.metric("Category Accuracy", f"{evaluation['category_accuracy']:.0%}")
    eval_col3.metric("Review Accuracy", f"{evaluation['human_review_accuracy']:.0%}")
    eval_col4.metric("Review Rate", f"{evaluation['review_rate']:.0%}")

    st.subheader("Evaluation Results")
    st.dataframe(evaluation["rows"], use_container_width=True, hide_index=True)

with tab_business:
    st.subheader("Problem")
    st.write(
        "Customer service teams in energy supply spend time reading and routing repetitive cases "
        "before real resolution work even starts."
    )

    business_col1, business_col2, business_col3 = st.columns(3)
    business_col1.metric("Target Triage Time Reduction", "30-50%")
    business_col2.metric("First-Time-Right Routing", "Higher")
    business_col3.metric("Missing-Info Back-and-Forth", "Lower")

    st.subheader("What This Prototype Demonstrates")
    st.markdown(
        """
        - structured triage thinking, not just generic text classification
        - transparent service routing and human-review controls
        - measurable evaluation against labeled examples
        - a path from prototype to operational implementation
        """
    )

with tab_arch:
    st.subheader("Architecture Flow")
    st.code(
        "Customer message -> normalize -> classify -> extract fields -> detect missing info "
        "-> add risk flags -> route -> human review decision -> response draft -> evaluation",
        language="text",
    )

    st.subheader("Implementation Components")
    st.markdown(
        """
        - `app.py`: Streamlit showcase and demo flow
        - `service.py`: deterministic service logic
        - `models.py`: typed result objects
        - `examples.py`: labeled sample cases
        - `evaluation.py`: sample-case evaluation metrics
        """
    )
