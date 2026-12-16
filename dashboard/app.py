
"""Colorful editorial dashboard for AI Evaluation Automation."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DEFAULT_REPORT = (
    PROJECT_ROOT
    / "evaluation_runs"
    / "reports"
    / "mock-evaluation-report.json"
)


# ---------------------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------------------

st.set_page_config(
    page_title="AI Evaluation Studio",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------
# VISUAL DESIGN
# ---------------------------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

    :root {
        --ink: #25233a;
        --muted: #77758a;
        --purple: #7356d8;
        --coral: #f07868;
        --teal: #35a99b;
        --blue: #477ed8;
        --cream: #faf9f6;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: #faf9f6;
        color: var(--ink);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(
            165deg,
            #292342 0%,
            #40305e 55%,
            #514078 100%
        );
    }

    [data-testid="stSidebar"] * {
        color: #f7f3ff !important;
    }

    [data-testid="stSidebar"] input {
        color: #25233a !important;
        background: white !important;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #ddd5f3 !important;
    }

    .block-container {
        padding-top: 2.2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    h1, h2, h3 {
        color: #25233a;
    }

    h1 {
        font-family: 'Playfair Display', serif !important;
        font-size: 2.7rem !important;
        letter-spacing: -1.2px;
    }

    h2 {
        font-family: 'Playfair Display', serif !important;
        font-size: 1.75rem !important;
        letter-spacing: -0.4px;
    }

    h3 {
        font-size: 1.12rem !important;
        font-weight: 800 !important;
    }

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #eeebf2;
        border-radius: 17px;
        padding: 18px 20px;
        box-shadow: 0 5px 18px rgba(48, 37, 75, 0.045);
    }

    [data-testid="stMetricLabel"] {
        color: #77758a !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #292342 !important;
        font-weight: 800 !important;
    }

    [data-testid="stMetricDelta"] {
        font-size: 0.8rem;
    }

    [data-testid="stTabs"] button {
        font-weight: 700;
        color: #77758a;
    }

    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #7356d8 !important;
        border-bottom-color: #7356d8 !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #eeebf2;
        border-radius: 14px;
        overflow: hidden;
    }

    .section-kicker {
        color: #8c80ae;
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .status-card {
        padding: 17px 20px;
        border-radius: 15px;
        margin: 10px 0 20px 0;
        font-weight: 700;
    }

    .status-mock {
        color: #8b5414;
        background: #fff1d8;
        border: 1px solid #f6dcae;
    }

    .status-real {
        color: #216d58;
        background: #e1f5ed;
        border: 1px solid #bce8d7;
    }

    .status-unknown {
        color: #66538f;
        background: #eee8fb;
        border: 1px solid #d8c9f5;
    }

    .info-card {
        background: white;
        border: 1px solid #eeebf2;
        border-radius: 16px;
        padding: 19px 21px;
        margin-bottom: 14px;
    }

    .info-label {
        color: #858197;
        font-size: 0.76rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .info-value {
        color: #292342;
        font-size: 1.15rem;
        font-weight: 800;
        margin-top: 6px;
        overflow-wrap: anywhere;
    }

    .footer {
        color: #9995a8;
        font-size: 0.8rem;
        text-align: center;
        padding: 25px 0 5px 0;
    }

    div[data-testid="stExpander"] {
        background: white;
        border: 1px solid #eeebf2;
        border-radius: 14px;
    }

    .stDownloadButton button {
        background: #7356d8;
        color: white;
        border: 0;
        border-radius: 10px;
        font-weight: 700;
    }

    .stDownloadButton button:hover {
        background: #5d43bd;
        color: white;
    }

    hr {
        border-color: #ece8f1;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------
# DATA LOADING
# ---------------------------------------------------------------------

def load_report(report_path: Path) -> dict:
    if not report_path.exists():
        raise FileNotFoundError(
            f"Report not found: {report_path}"
        )

    try:
        with report_path.open("r", encoding="utf-8") as file:
            report = json.load(file)

    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON report: {exc}"
        ) from exc

    if not isinstance(report, dict):
        raise ValueError("Report must be a JSON object.")

    if report.get("report_type") != "ai_evaluation_report":
        raise ValueError("Unsupported report type.")

    if not isinstance(report.get("summary"), dict):
        raise ValueError("Report summary is missing.")

    if not isinstance(report.get("runs"), list):
        raise ValueError("Report runs must be a list.")

    return report


def percentage(value) -> str:
    if not isinstance(value, (int, float)):
        return "N/A"

    return f"{value * 100:.1f}%"


def render_info_card(label: str, value: str) -> None:
    st.markdown(
        f"""
        <div class="info-card">
            <div class="info-label">{label}</div>
            <div class="info-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------
# EXECUTION CONTEXT
# ---------------------------------------------------------------------

def render_execution_context(context: dict) -> None:
    if not context:
        st.markdown(
            """
            <div class="status-card status-unknown">
                Execution context is missing.
                Evaluation type is unverified.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    is_real = context.get("is_real_model_evaluation")

    if is_real is False:
        st.markdown(
            """
            <div class="status-card status-mock">
                ✳ SYNTHETIC MOCK RUN — These metrics validate
                the technical pipeline only. They are NOT
                model performance.
            </div>
            """,
            unsafe_allow_html=True,
        )

    elif is_real is True:
        st.markdown(
            """
            <div class="status-card status-real">
                ✓ Report identifies this as a real model evaluation.
            </div>
            """,
            unsafe_allow_html=True,
        )

    else:
        st.markdown(
            """
            <div class="status-card status-unknown">
                Evaluation type has not been verified.
            </div>
            """,
            unsafe_allow_html=True,
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        render_info_card(
            "Run Type",
            str(context.get("run_type", "Unknown")),
        )

    with col2:
        render_info_card(
            "External API Called",
            str(context.get("external_api_called", "Unknown")),
        )

    with col3:
        render_info_card(
            "Gold Labels in Evaluator Input",
            str(
                context.get(
                    "gold_labels_used_as_evaluator_input",
                    "Unknown",
                )
            ),
        )

    st.caption(
        f"Evaluator: {context.get('evaluator_type', 'Unknown')}"
    )

    if context.get("notice"):
        st.info(context["notice"])


# ---------------------------------------------------------------------
# CONFUSION MATRIX COLORING
# Does not require matplotlib.
# ---------------------------------------------------------------------

def color_confusion_matrix(value):
    try:
        numeric_value = float(value)
    except (TypeError, ValueError):
        return ""

    if numeric_value > 0:
        return (
            "background-color: #e6ddff;"
            "color: #39266f;"
            "font-weight: 800;"
        )

    return (
        "background-color: #faf7ff;"
        "color: #77758a;"
    )


# ---------------------------------------------------------------------
# QUALITY METRICS
# ---------------------------------------------------------------------

def render_metrics(metrics: dict) -> None:
    dimensions = metrics.get("dimensions", {})
    overall = metrics.get("overall", {})

    st.markdown(
        '<div class="section-kicker">Performance snapshot</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Overall Evaluation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Exact Matches",
        overall.get("exact_matches", 0),
    )

    col2.metric(
        "Total Scenarios",
        overall.get("total_scenarios", 0),
    )

    col3.metric(
        "Exact Match Accuracy",
        percentage(overall.get("exact_match_accuracy")),
    )

    st.divider()

    st.markdown(
        '<div class="section-kicker">Quality dimensions</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Evaluation Quality")

    chart_rows = []

    for name, data in dimensions.items():
        chart_rows.append(
            {
                "Dimension": name.replace("_", " ").title(),
                "Accuracy": data.get("accuracy", 0) * 100,
                "Macro F1": data.get("macro_f1", 0) * 100,
                "Weighted F1": data.get("weighted_f1", 0) * 100,
            }
        )

    if chart_rows:
        chart_df = pd.DataFrame(chart_rows).set_index("Dimension")

        st.bar_chart(
            chart_df,
            y=["Accuracy", "Macro F1", "Weighted F1"],
            height=270,
        )

    st.divider()

    for dimension_name, dimension_data in dimensions.items():

        st.markdown(
            '<div class="section-kicker">Detailed analysis</div>',
            unsafe_allow_html=True,
        )

        st.subheader(
            dimension_name.replace("_", " ").title()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Accuracy",
            percentage(dimension_data.get("accuracy")),
        )

        col2.metric(
            "Macro F1",
            percentage(dimension_data.get("macro_f1")),
        )

        col3.metric(
            "Weighted F1",
            percentage(dimension_data.get("weighted_f1")),
        )

        # Confusion Matrix
        confusion = dimension_data.get("confusion_matrix", {})

        if confusion:
            st.markdown("**Confusion Matrix**")

            st.caption(
                "Rows represent Gold Labels. "
                "Columns represent evaluator predictions."
            )

            matrix_df = pd.DataFrame(confusion).T

            matrix_df.index.name = "Gold Label"
            matrix_df.columns.name = "Predicted Label"

            styled_matrix = (
                matrix_df.style
                .map(color_confusion_matrix)
                .format("{:.0f}")
            )

            st.dataframe(
                styled_matrix,
                use_container_width=True,
            )

        # Per-label metrics
        per_label = dimension_data.get("per_label", {})

        if per_label:
            st.markdown("**Per-label Metrics**")

            rows = []

            for label, values in per_label.items():
                rows.append(
                    {
                        "Label": label,
                        "Support": values.get("support", 0),
                        "Precision": percentage(
                            values.get("precision")
                        ),
                        "Recall": percentage(
                            values.get("recall")
                        ),
                        "F1": percentage(
                            values.get("f1")
                        ),
                    }
                )

            st.dataframe(
                pd.DataFrame(rows),
                use_container_width=True,
                hide_index=True,
            )

        st.divider()


# ---------------------------------------------------------------------
# RUN RECORDS
# ---------------------------------------------------------------------

def render_runs(runs: list) -> None:
    if not runs:
        st.info("No run records available.")
        return

    rows = []

    for run in runs:
        output = run.get("output") or {}

        rows.append(
            {
                "Test ID": run.get("test_id"),
                "Status": run.get("status"),
                "Provider": run.get("provider"),
                "Model": run.get("model"),
                "Latency (ms)": run.get("latency_ms"),
                "Factuality": output.get("factuality"),
                "Source Groundedness": output.get(
                    "source_groundedness"
                ),
                "Confidence": output.get("confidence"),
            }
        )

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    st.subheader("Run Details")

    for index, run in enumerate(runs, start=1):

        title = (
            f"{index}. {run.get('test_id', 'Unknown')} "
            f"— {run.get('status', 'Unknown')}"
        )

        with st.expander(title):

            output = run.get("output") or {}

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Run ID**")
                st.code(run.get("run_id", "N/A"))

                st.markdown("**Provider / Model**")

                st.write(
                    f"{run.get('provider', 'N/A')} / "
                    f"{run.get('model', 'N/A')}"
                )

                st.markdown("**Prompt Version**")
                st.write(run.get("prompt_version", "N/A"))

            with col2:
                st.markdown("**Started At**")
                st.write(run.get("started_at", "N/A"))

                st.markdown("**Completed At**")
                st.write(run.get("completed_at", "N/A"))

                st.markdown("**Latency**")
                st.write(
                    f"{run.get('latency_ms', 'N/A')} ms"
                )

            st.markdown("**Evaluator Output**")
            st.json(output)

            if output.get("rationale"):
                st.markdown("**Rationale**")
                st.write(output["rationale"])

            if output.get("evidence_refs"):
                st.markdown("**Evidence References**")

                for evidence_ref in output["evidence_refs"]:
                    st.code(evidence_ref)

            if run.get("error"):
                st.error(str(run["error"]))


# ---------------------------------------------------------------------
# MAIN APPLICATION
# ---------------------------------------------------------------------

def main() -> None:

    # Sidebar
    st.sidebar.markdown(
        """
        <div style="padding: 12px 0 24px 0;">
            <div style="font-size: 2rem;">✳️</div>
            <div style="font-size: 1.3rem; font-weight: 800;">
                Evaluation Studio
            </div>
            <div style="font-size: 0.8rem; opacity: 0.75;">
                AI Quality Intelligence
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown("### REPORT SOURCE")

    report_path_text = st.sidebar.text_input(
        "Report JSON path",
        value=str(DEFAULT_REPORT),
    )

    report_path = Path(report_path_text)

    try:
        report = load_report(report_path)

    except (FileNotFoundError, ValueError, OSError) as exc:
        st.error(f"Could not load report: {exc}")
        st.stop()

    st.sidebar.success("Report loaded")
    st.sidebar.caption(str(report_path))

    st.sidebar.divider()

    st.sidebar.markdown("### DATASET")

    st.sidebar.write(
        report.get("gold_label_dataset_id", "N/A")
    )

    st.sidebar.caption(
        f"Version {report.get('gold_label_version', 'N/A')}"
    )

    summary = report["summary"]
    metrics = report.get("metrics")
    runs = report["runs"]
    context = report.get("execution_context", {})
    # Hero
    st.html(
        """
        <div style="
            position: relative;
            overflow: hidden;
            background: linear-gradient(
                120deg,
                #292342 0%,
                #40305e 58%,
                #6550a0 100%
            );
            border-radius: 26px;
            padding: 42px;
            margin-bottom: 30px;
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 14px 35px rgba(41,35,66,0.16);
        ">

            <div style="
                color: #c7b7ff;
                font-size: 0.76rem;
                font-weight: 800;
                text-transform: uppercase;
                letter-spacing: 3px;
                margin-bottom: 17px;
            ">
                ✳ AI QUALITY INTELLIGENCE
            </div>

            <div style="
                font-family: Georgia, serif;
                color: #ffffff;
                font-size: 3rem;
                font-weight: 700;
                line-height: 1.12;
                letter-spacing: -1px;
                margin-bottom: 16px;
            ">
                Evaluation,<br>
                made visible.
            </div>

            <div style="
                color: #e1dcef;
                font-size: 1.02rem;
                line-height: 1.8;
                max-width: 650px;
            ">
                Monitor evaluation runs, compare model judgments
                with human-approved labels, and explore
                evidence-backed AI quality results.
            </div>

            <div style="
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
                margin-top: 25px;
            ">
                <span style="
                    background: rgba(190,168,255,0.18);
                    color: #e6dcff;
                    border: 1px solid rgba(210,195,255,0.25);
                    padding: 8px 14px;
                    border-radius: 30px;
                    font-size: 0.78rem;
                    font-weight: 700;
                ">
                    Evidence-based
                </span>

                <span style="
                    background: rgba(90,210,183,0.15);
                    color: #a9f0dc;
                    border: 1px solid rgba(90,210,183,0.25);
                    padding: 8px 14px;
                    border-radius: 30px;
                    font-size: 0.78rem;
                    font-weight: 700;
                ">
                    Human-reviewed
                </span>

                <span style="
                    background: rgba(255,155,139,0.15);
                    color: #ffc0b4;
                    border: 1px solid rgba(255,155,139,0.25);
                    padding: 8px 14px;
                    border-radius: 30px;
                    font-size: 0.78rem;
                    font-weight: 700;
                ">
                    Quality monitoring
                </span>
            </div>

            <div style="
                position: absolute;
                right: 55px;
                top: 48px;
                width: 145px;
                height: 145px;
                border-radius: 50%;
                border: 1px solid rgba(255,255,255,0.15);
                background: radial-gradient(
                    circle,
                    rgba(190,168,255,0.22) 0%,
                    rgba(190,168,255,0.04) 65%,
                    transparent 70%
                );
                display: flex;
                align-items: center;
                justify-content: center;
                color: #ffffff;
                font-size: 4rem;
                font-weight: 300;
            ">
                ✳
            </div>

        </div>
        """
    )

    # Overview KPIs
    st.markdown(
        '<div class="section-kicker">At a glance</div>',
        unsafe_allow_html=True,
    )

    st.header("Evaluation Overview")

    overall = (
        metrics.get("overall", {})
        if isinstance(metrics, dict)
        else {}
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Runs",
        summary.get("total_runs", 0),
    )

    col2.metric(
        "Successful",
        summary.get("successful_runs", 0),
    )

    col3.metric(
        "Failed",
        summary.get("failed_runs", 0),
    )

    col4.metric(
        "Exact Match",
        percentage(
            overall.get("exact_match_accuracy")
        ),
    )

    st.caption(
        f"Dataset: {report.get('gold_label_dataset_id', 'N/A')} "
        f"· Version {report.get('gold_label_version', 'N/A')}"
    )

    st.divider()

    # Execution Context
    st.markdown(
        '<div class="section-kicker">Trust & transparency</div>',
        unsafe_allow_html=True,
    )

    st.header("Execution Context")

    render_execution_context(context)

    st.divider()

    # Navigation tabs
    tab_overview, tab_metrics, tab_runs, tab_raw = st.tabs(
        [
            "✳️ Overview",
            "📊 Quality Metrics",
            "🧾 Run Records",
            "📁 Raw Report",
        ]
    )

    # Overview tab
    with tab_overview:

        st.subheader("Evaluation Snapshot")

        if isinstance(metrics, dict):

            dimensions = metrics.get("dimensions", {})

            for name, data in dimensions.items():

                col1, col2 = st.columns([2, 1])

                with col1:
                    st.write(
                        name.replace("_", " ").title()
                    )

                with col2:
                    st.write(
                        f"**{percentage(data.get('accuracy'))} accuracy**"
                    )

        st.info(
            "A successful run means the evaluation process "
            "completed technically. It does not mean the "
            "prediction matched the Gold Label."
        )

    # Quality Metrics tab
    with tab_metrics:

        if isinstance(metrics, dict):
            render_metrics(metrics)

        else:
            st.warning(
                "Metrics are not available in this report."
            )

    # Run Records tab
    with tab_runs:

        st.subheader("Evaluation Run Records")

        render_runs(runs)

    # Raw Report tab
    with tab_raw:

        st.subheader("Raw Evaluation Report")

        st.json(report)

        report_json = json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
        )

        st.download_button(
            label="Download JSON Report",
            data=report_json,
            file_name="ai-evaluation-report.json",
            mime="application/json",
        )

    # Footer
    st.markdown(
        """
        <div class="footer">
            AI Evaluation Automation Framework
            &nbsp;·&nbsp; Human-approved Gold Labels
            &nbsp;·&nbsp; Evidence-based Evaluation
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
