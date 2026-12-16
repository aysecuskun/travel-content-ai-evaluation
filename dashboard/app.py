
"""AI Evaluation Studio — Evaluation Dashboard."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent

REPORT_DIRECTORIES = [
    PROJECT_ROOT / "datasets" / "galata-tower" / "reports",
    PROJECT_ROOT / "evaluation_runs" / "reports",
]


def discover_report_options() -> dict[str, Path]:
    reports = {}

    for directory in REPORT_DIRECTORIES:
        if not directory.exists():
            continue

        for path in directory.rglob("*.json"):
            try:
                load_report(path)
            except (FileNotFoundError, ValueError, OSError):
                continue

            label = path.stem.replace("-", " ").replace("_", " ")
            reports[label] = path

    return dict(
        sorted(
            reports.items(),
            key=lambda item: item[1].stat().st_mtime,
            reverse=True,
        )
    )


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Evaluation Studio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# DESIGN SYSTEM
# ============================================================

st.markdown(
    """
    <style>
    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap'
    );

    :root {
        --ink: #25233a;
        --muted: #77758a;
        --purple: #7356d8;
        --cream: #faf9f6;
        --border: #eeebf2;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: var(--cream);
        color: var(--ink);
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(
            165deg, #292342 0%, #40305e 55%, #514078 100%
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

    h1, h2 {
        font-family: 'Playfair Display', serif !important;
        color: #25233a;
    }

    h1 {
        font-size: 2.35rem !important;
        letter-spacing: -1px;
    }

    h2 {
        font-size: 1.65rem !important;
    }

    h3 {
        color: #292342;
        font-size: 1.08rem !important;
        font-weight: 800 !important;
    }

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 17px 19px;
        box-shadow: 0 4px 15px rgba(48, 37, 75, 0.04);
    }

    [data-testid="stMetricLabel"] {
        color: #77758a !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #292342 !important;
        font-weight: 800 !important;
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
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
    }

    .section-kicker {
        color: #8c80ae;
        font-size: .7rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .status-card {
        padding: 14px 18px;
        border-radius: 13px;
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
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 17px 19px;
        margin-bottom: 12px;
    }

    .info-label {
        color: #858197;
        font-size: .72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .info-value {
        color: #292342;
        font-size: 1.08rem;
        font-weight: 800;
        margin-top: 6px;
        overflow-wrap: anywhere;
    }

    div[data-testid="stExpander"] {
        background: white;
        border: 1px solid var(--border);
        border-radius: 12px;
    }

    .stDownloadButton button {
        background: #7356d8;
        color: white;
        border: 0;
        border-radius: 9px;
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


# ============================================================
# DATA LOADING AND VALIDATION
# ============================================================


def load_report(report_path: Path) -> dict[str, Any]:
    if not report_path.exists():
        raise FileNotFoundError(f"Report not found: {report_path}")

    try:
        with report_path.open("r", encoding="utf-8") as file:
            report = json.load(file)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON report: {exc}") from exc

    if not isinstance(report, dict):
        raise ValueError("Report must be a JSON object.")

    report_type = report.get("report_type")

    if report_type == "ai_evaluation_report":
        if not isinstance(report.get("summary"), dict):
            raise ValueError("Report summary is missing.")
        if not isinstance(report.get("runs"), list):
            raise ValueError("Report runs must be a list.")

    elif report_type == "single_scenario_live_pilot":
        for field in ("model_decision", "gold_label", "usage"):
            if not isinstance(report.get(field), dict):
                raise ValueError(f"Report field is missing: {field}")

    elif report_type == "bulk_live_evaluation":
        if not isinstance(report.get("summary"), dict):
            raise ValueError("Bulk report summary is missing.")
        if not isinstance(report.get("scenario_results"), list):
            raise ValueError("Bulk report scenario_results must be a list.")

    else:
        raise ValueError(f"Unsupported report type: {report_type}")

    return report


def percentage(value: Any) -> str:
    if not isinstance(value, (int, float)):
        return "N/A"
    return f"{value * 100:.1f}%"


def render_info_card(label: str, value: Any) -> None:
    st.markdown(
        f"""
        <div class="info-card">
            <div class="info-label">{label}</div>
            <div class="info-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_heading(title: str, subtitle: str) -> None:
    st.markdown(
        '<div class="section-kicker">AI QUALITY INTELLIGENCE</div>',
        unsafe_allow_html=True,
    )
    st.title(title)
    st.caption(subtitle)


# ============================================================
# CHARTS
# ============================================================

def render_factuality_pie_chart(counts: dict[str, int]) -> None:
    labels = ["correct", "partially_correct", "incorrect"]

    chart_data = pd.DataFrame(
        [
            {"Factuality": label, "Count": counts.get(label, 0)}
            for label in labels
            if counts.get(label, 0) > 0
        ]
    )

    if chart_data.empty:
        st.info("No factuality predictions available.")
        return

    st.subheader("Factuality Distribution")

    st.vega_lite_chart(
        chart_data,
        {
            "mark": {
                "type": "arc",
                "innerRadius": 55,
                "tooltip": True,
            },
            "encoding": {
                "theta": {
                    "field": "Count",
                    "type": "quantitative",
                },
                "color": {
                    "field": "Factuality",
                    "type": "nominal",
                    "scale": {
                        "domain": [
                            "correct",
                            "partially_correct",
                            "incorrect",
                        ],
                        "range": [
                            "#35a99b",
                            "#e7ad55",
                            "#f07868",
                        ],
                    },
                    "legend": {"title": "Model Prediction"},
                },
                "tooltip": [
                    {"field": "Factuality", "type": "nominal"},
                    {"field": "Count", "type": "quantitative"},
                ],
            },
            "view": {"stroke": None},
        },
        use_container_width=True,
    )

    total = int(chart_data["Count"].sum())
    st.caption(f"Total predictions represented: {total}")


def factuality_counts_from_runs(
    runs: list[dict[str, Any]],
) -> dict[str, int]:
    counts = {
        "correct": 0,
        "partially_correct": 0,
        "incorrect": 0,
    }

    for run in runs:
        output = run.get("output") or {}
        label = output.get("factuality")

        if label in counts:
            counts[label] += 1

    return counts


def render_quality_chart(metrics: dict[str, Any]) -> None:
    dimensions = metrics.get("dimensions", {})
    rows = []

    for name, data in dimensions.items():
        rows.append(
            {
                "Dimension": name.replace("_", " ").title(),
                "Accuracy": (data.get("accuracy") or 0) * 100,
                "Macro F1": (data.get("macro_f1") or 0) * 100,
                "Weighted F1": (data.get("weighted_f1") or 0) * 100,
            }
        )

    if not rows:
        st.info("Quality dimension metrics are not available.")
        return

    chart_df = pd.DataFrame(rows).set_index("Dimension")

    st.subheader("Quality Dimensions")
    st.bar_chart(
        chart_df,
        y=["Accuracy", "Macro F1", "Weighted F1"],
        height=300,
    )


# ============================================================
# EXECUTION CONTEXT
# ============================================================

def render_execution_context(context: dict[str, Any]) -> None:
    if not context:
        st.warning("Execution context is missing. Evaluation type is unverified.")
        return

    is_real = context.get("is_real_model_evaluation")

    if is_real is False:
        message = (
            "SYNTHETIC MOCK RUN — These metrics validate the technical "
            "pipeline, not model performance."
        )
        css_class = "status-mock"
    elif is_real is True:
        message = "Report identifies this as a real model evaluation."
        css_class = "status-real"
    else:
        message = "Evaluation type has not been verified."
        css_class = "status-unknown"

    st.markdown(
        f'<div class="status-card {css_class}">{message}</div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        render_info_card("Run Type", context.get("run_type", "Unknown"))

    with col2:
        render_info_card(
            "External API Called",
            context.get("external_api_called", "Unknown"),
        )

    with col3:
        render_info_card(
            "Gold Labels in Evaluator Input",
            context.get("gold_labels_used_as_evaluator_input", "Unknown"),
        )

    st.caption(f"Evaluator: {context.get('evaluator_type', 'Unknown')}")

    if context.get("notice"):
        st.info(context["notice"])


# ============================================================
# QUALITY METRICS AND CONFUSION MATRIX
# ============================================================

def color_confusion_matrix(value: Any) -> str:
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

    return "background-color: #faf7ff; color: #77758a;"


def render_metrics(metrics: dict[str, Any]) -> None:
    overall = metrics.get("overall", {})
    dimensions = metrics.get("dimensions", {})

    st.subheader("Overall Evaluation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Exact Matches", overall.get("exact_matches", 0))
    col2.metric("Total Scenarios", overall.get("total_scenarios", 0))
    col3.metric(
        "Exact Match Accuracy",
        percentage(overall.get("exact_match_accuracy")),
    )

    st.divider()

    render_quality_chart(metrics)

    st.divider()
    st.subheader("Detailed Quality Analysis")

    for dimension_name, dimension_data in dimensions.items():
        with st.expander(
            dimension_name.replace("_", " ").title(),
            expanded=True,
        ):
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

                st.dataframe(
                    matrix_df.style
                    .map(color_confusion_matrix)
                    .format("{:.0f}"),
                    use_container_width=True,
                )

            per_label = dimension_data.get("per_label", {})

            if per_label:
                st.markdown("**Per-label Metrics**")

                rows = []
                for label, values in per_label.items():
                    rows.append(
                        {
                            "Label": label,
                            "Support": values.get("support", 0),
                            "Precision": percentage(values.get("precision")),
                            "Recall": percentage(values.get("recall")),
                            "F1": percentage(values.get("f1")),
                        }
                    )

                st.dataframe(
                    pd.DataFrame(rows),
                    use_container_width=True,
                    hide_index=True,
                )


# ============================================================
# RUN RECORDS
# ============================================================

def render_runs(runs: list[dict[str, Any]]) -> None:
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
                "Source Groundedness": output.get("source_groundedness"),
                "Confidence": output.get("confidence"),
            }
        )

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )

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
                st.write(f"{run.get('latency_ms', 'N/A')} ms")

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


# ============================================================
# LIVE PILOT
# ============================================================

def render_live_pilot(report: dict[str, Any]) -> None:
    decision = report["model_decision"]
    gold = report["gold_label"]
    usage = report["usage"]

    if report.get("status") == "success":
        st.markdown(
            '<div class="status-card status-real">'
            'REAL MODEL RUN — Provider evaluation completed.'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        st.warning(f"Pilot status: {report.get('status', 'Unknown')}")

    st.subheader("Evaluation Result")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Model Decision", decision.get("factuality", "N/A"))
    col2.metric("Gold Label", gold.get("value", "N/A"))
    col3.metric(
        "Agreement",
        "Yes" if report.get("agreement") else "No",
    )
    col4.metric("Confidence", percentage(decision.get("confidence")))

    st.divider()
    st.subheader("Token Usage & Estimated Cost")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Input Tokens", f"{usage.get('input_tokens', 0):,}")
    col2.metric("Output Tokens", f"{usage.get('output_tokens', 0):,}")
    col3.metric("Total Tokens", f"{usage.get('total_tokens', 0):,}")
    col4.metric(
        "Estimated Cost",
        f"${report.get('estimated_cost_usd', 0):.7f}",
    )

    st.caption(
        "Estimated cost is based on provider-reported token usage "
        "and the pricing recorded in this report. Taxes or other fees "
        "may not be included."
    )

    st.divider()
    st.subheader("Model Rationale")
    st.write(decision.get("rationale", "No rationale available."))

    evidence_refs = decision.get("evidence_refs", [])

    if evidence_refs:
        st.subheader("Evidence References")
        for evidence_ref in evidence_refs:
            st.code(evidence_ref)

    st.divider()
    st.subheader("Execution Details")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Test ID:**", report.get("test_id", "N/A"))
        st.write(
            "**Provider / Model:**",
            f"{report.get('provider', 'N/A')} / "
            f"{report.get('model', 'N/A')}",
        )
        st.write("**Prompt Version:**", report.get("prompt_version", "N/A"))

    with col2:
        st.write("**Created At:**", report.get("created_at", "N/A"))
        st.write("**Response ID:**", report.get("response_id", "N/A"))
        st.write(
            "**Gold Label sent to model:**",
            gold.get("sent_to_model", "Unknown"),
        )

    st.write(
        "**Input snapshot excludes Gold Label:**",
        report.get("input_snapshot_excludes_gold_label", "Unknown"),
    )
    st.write("**Workflow ready:**", report.get("workflow_ready", "Unknown"))

    st.subheader("Run Record")
    st.code(report.get("run_record_path", "N/A"))

    if report.get("notes"):
        st.caption(report["notes"])


# ============================================================
# SIDEBAR
# ============================================================

def render_sidebar() -> Path:
    st.sidebar.markdown(
        """
        <div style="padding:12px 0 22px 0;">
            <div style="font-size:2rem;">📊</div>
            <div style="font-size:1.3rem;font-weight:800;">
                Evaluation Studio
            </div>
            <div style="font-size:.8rem;opacity:.75;">
                AI Quality Intelligence
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown("### REPORT SOURCE")

    report_options = discover_report_options()

    if not report_options:
        st.sidebar.error("No supported reports found.")
        st.stop()

    selected_report = st.sidebar.selectbox(
        "Select Report",
        options=list(report_options.keys()),
    )

    report_path = report_options[selected_report]

    st.sidebar.caption(
        f"{len(report_options)} supported reports discovered"
    )

    with st.sidebar.expander("Advanced: custom report path"):
        custom_path = st.text_input(
            "Report JSON path",
            value=str(report_path),
        )

        if custom_path.strip():
            report_path = Path(custom_path.strip())

    st.sidebar.divider()
    return report_path
# ============================================================
# MOCK REPORT VIEW
# ============================================================

def render_mock_dashboard(report: dict[str, Any]) -> None:
    summary = report["summary"]
    metrics = report.get("metrics")
    runs = report["runs"]
    context = report.get("execution_context", {})

    overall = (
        metrics.get("overall", {})
        if isinstance(metrics, dict)
        else {}
    )

    render_page_heading(
        "Evaluation Overview",
        "Monitor evaluation runs, quality dimensions and model predictions.",
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Runs", summary.get("total_runs", 0))
    col2.metric("Successful", summary.get("successful_runs", 0))
    col3.metric("Failed", summary.get("failed_runs", 0))
    col4.metric(
        "Exact Match",
        percentage(overall.get("exact_match_accuracy")),
    )

    st.caption(
        f"Dataset: {report.get('gold_label_dataset_id', 'N/A')} "
        f"· Version {report.get('gold_label_version', 'N/A')}"
    )

    st.divider()

    st.markdown(
        '<div class="section-kicker">DASHBOARD OVERVIEW</div>',
        unsafe_allow_html=True,
    )

    # Main dashboard charts are visible without opening another tab.
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        if isinstance(metrics, dict):
            render_quality_chart(metrics)
        else:
            st.info("Quality metrics are not available.")

    with chart_col2:
        render_factuality_pie_chart(
            factuality_counts_from_runs(runs)
        )

    st.caption(
        "Synthetic mock results validate the evaluation pipeline; "
        "they must not be interpreted as real model performance."
    )

    st.divider()

    st.markdown(
        '<div class="section-kicker">TRUST & TRANSPARENCY</div>',
        unsafe_allow_html=True,
    )
    st.header("Execution Context")
    render_execution_context(context)

    st.divider()

    tab_overview, tab_metrics, tab_runs, tab_raw = st.tabs(
        [
            "Overview",
            "Quality Metrics",
            "Run Records",
            "Raw Report",
        ]
    )

    with tab_overview:
        st.subheader("Evaluation Snapshot")

        if isinstance(metrics, dict):
            dimensions = metrics.get("dimensions", {})

            if dimensions:
                rows = [
                    {
                        "Dimension": name.replace("_", " ").title(),
                        "Accuracy": percentage(data.get("accuracy")),
                        "Macro F1": percentage(data.get("macro_f1")),
                        "Weighted F1": percentage(data.get("weighted_f1")),
                    }
                    for name, data in dimensions.items()
                ]

                st.dataframe(
                    pd.DataFrame(rows),
                    use_container_width=True,
                    hide_index=True,
                )

        st.info(
            "A successful run means the evaluation process completed "
            "technically. It does not mean the prediction matched "
            "the Gold Label."
        )

    with tab_metrics:
        if isinstance(metrics, dict):
            render_metrics(metrics)
        else:
            st.warning("Metrics are not available in this report.")

    with tab_runs:
        st.subheader("Evaluation Run Records")
        render_runs(runs)

    with tab_raw:
        st.subheader("Raw Evaluation Report")
        st.json(report)

        st.download_button(
            label="Download JSON Report",
            data=json.dumps(report, ensure_ascii=False, indent=2),
            file_name="ai-evaluation-report.json",
            mime="application/json",
        )


# ============================================================
# LIVE PILOT VIEW
# ============================================================

def render_live_dashboard(report: dict[str, Any]) -> None:
    decision = report["model_decision"]

    render_page_heading(
        "Live Evaluation Overview",
        "Single-scenario evaluation using a live model provider.",
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Test ID", report.get("test_id", "N/A"))
    col2.metric("Model", report.get("model", "N/A"))
    col3.metric(
        "Agreement",
        "Yes" if report.get("agreement") else "No",
    )
    col4.metric(
        "Estimated Cost",
        f"${report.get('estimated_cost_usd', 0):.7f}",
    )

    st.divider()

    chart_col, result_col = st.columns([1, 1])

    with chart_col:
        factuality = decision.get("factuality")
        counts = {factuality: 1} if factuality else {}
        render_factuality_pie_chart(counts)

        st.warning(
            "Sample size: 1. This chart represents one scenario only "
            "and is not a measure of general model performance."
        )

    with result_col:
        st.subheader("Evaluation Snapshot")

        render_info_card(
            "Model Decision",
            decision.get("factuality", "N/A"),
        )
        render_info_card(
            "Gold Label",
            report["gold_label"].get("value", "N/A"),
        )
        render_info_card(
            "Agreement",
            "Yes" if report.get("agreement") else "No",
        )

    st.divider()

    tab_results, tab_raw = st.tabs(
        ["Live Pilot Details", "Raw Report"]
    )

    with tab_results:
        render_live_pilot(report)

    with tab_raw:
        st.subheader("Raw Live Pilot Report")
        st.json(report)

        st.download_button(
            label="Download Live Pilot JSON",
            data=json.dumps(report, ensure_ascii=False, indent=2),
            file_name="GAL-ACC-001-live-pilot-report.json",
            mime="application/json",
        )




def render_bulk_live_dashboard(report: dict[str, Any]) -> None:
    summary = report["summary"]
    results = report["scenario_results"]

    render_page_heading(
        "Bulk Live Evaluation",
        "28 real-model scenario evaluations for Galata Tower.",
    )

    st.markdown(
        '<div class="status-card status-real">'
        'REAL MODEL EVALUATION — Live provider calls completed.'
        '</div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Evaluated", summary.get("evaluated_scenarios", 0))
    col2.metric("Successful", summary.get("successful", 0))
    col3.metric("Failed", summary.get("failed", 0))
    col4.metric(
        "Gold Label Agreement",
        percentage(summary.get("agreement_rate")),
    )

    st.divider()
    st.subheader("Evaluation Analytics")

    chart_col1, chart_col2 = st.columns(2)

    # --------------------------------------------------------
    # CHART 1 — GOLD LABEL AGREEMENT (DONUT)
    # --------------------------------------------------------

    with chart_col1:
        st.markdown("**Gold Label Agreement**")

        agreement_data = pd.DataFrame([
            {
                "Result": "Agreement",
                "Count": summary.get("agreements", 0),
            },
            {
                "Result": "Disagreement",
                "Count": summary.get("disagreements", 0),
            },
        ])

        agreement_data = agreement_data[
            agreement_data["Count"] > 0
        ]

        if not agreement_data.empty:
            st.vega_lite_chart(
                agreement_data,
                {
                    "mark": {
                        "type": "arc",
                        "innerRadius": 65,
                        "tooltip": True,
                    },
                    "encoding": {
                        "theta": {
                            "field": "Count",
                            "type": "quantitative",
                        },
                        "color": {
                            "field": "Result",
                            "type": "nominal",
                            "scale": {
                                "domain": [
                                    "Agreement",
                                    "Disagreement",
                                ],
                                "range": [
                                    "#35a99b",
                                    "#e7ad55",
                                ],
                            },
                            "legend": {
                                "title": "Comparison",
                            },
                        },
                        "tooltip": [
                            {
                                "field": "Result",
                                "type": "nominal",
                            },
                            {
                                "field": "Count",
                                "type": "quantitative",
                            },
                        ],
                    },
                    "view": {"stroke": None},
                },
                use_container_width=True,
            )
        else:
            st.info("No agreement data available.")

        st.caption(
            f"{summary.get('agreements', 0)} agreements · "
            f"{summary.get('disagreements', 0)} disagreements"
        )

    # --------------------------------------------------------
    # CHART 2 — MODEL DECISION DISTRIBUTION
    # --------------------------------------------------------

    with chart_col2:
        st.markdown("**Scenario Decision Distribution**")

        decision_counts: dict[str, int] = {}

        for item in results:
            decision = item.get("model_decision")

            # Support both string and dictionary decision formats.
            if isinstance(decision, dict):
                decision = decision.get(
                    "factuality",
                    decision.get("value", "unknown"),
                )

            label = str(decision or "unknown")

            decision_counts[label] = (
                decision_counts.get(label, 0) + 1
            )

        decision_data = pd.DataFrame([
            {
                "Model Decision": label,
                "Scenarios": count,
            }
            for label, count in sorted(decision_counts.items())
        ])

        if not decision_data.empty:
            st.bar_chart(
                decision_data.set_index("Model Decision"),
                y="Scenarios",
                height=300,
            )
        else:
            st.info("No model decision data available.")

    st.caption(
        "Agreement measures comparison with existing Gold Labels, "
        "not model accuracy. Decision distribution shows the model's "
        "predicted factuality labels."
    )

    st.divider()
    st.subheader("Token Usage & Estimated Cost")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Input Tokens", f"{summary.get('input_tokens', 0):,}")
    col2.metric("Output Tokens", f"{summary.get('output_tokens', 0):,}")
    col3.metric("Total Tokens", f"{summary.get('total_tokens', 0):,}")
    col4.metric(
        "Estimated Cost",
        f"${summary.get('estimated_cost_usd', 0):.7f}",
    )

    st.divider()
    st.subheader("Scenario Results")

    rows = []

    for item in results:
        decision = item.get("model_decision")
        gold_label = item.get("gold_label")

        if isinstance(decision, dict):
            decision = decision.get(
                "factuality",
                decision.get("value"),
            )

        if isinstance(gold_label, dict):
            gold_label = gold_label.get(
                "value",
                gold_label.get("factuality"),
            )

        rows.append({
            "Test ID": item.get("test_id"),
            "Status": item.get("status"),
            "Model Decision": decision,
            "Gold Label": gold_label,
            "Agreement": item.get("agreement"),
            "Estimated Cost (USD)": item.get("estimated_cost_usd"),
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Scenario Details")

    for item in results:
        test_id = item.get("test_id", "Unknown")

        with st.expander(test_id):
            st.write("**Status:**", item.get("status"))
            st.write("**Model Decision:**", item.get("model_decision"))
            st.write("**Gold Label:**", item.get("gold_label"))
            st.write("**Agreement:**", item.get("agreement"))

            if item.get("rationale"):
                st.markdown("**Rationale**")
                st.write(item["rationale"])

            if item.get("error"):
                st.error(str(item["error"]))

    with st.expander("Raw Bulk Evaluation Report"):
        st.json(report)

        st.download_button(
            "Download Bulk Live Report",
            data=json.dumps(report, ensure_ascii=False, indent=2),
            file_name="GALATA-ISSUE-1-bulk-live-report.json",
            mime="application/json",
        )

# ============================================================
# MAIN
# ============================================================

def main() -> None:
    report_path = render_sidebar()

    try:
        report = load_report(report_path)
    except (FileNotFoundError, ValueError, OSError) as exc:
        st.error(f"Could not load report: {exc}")
        st.stop()

    st.sidebar.success("Report loaded")
    st.sidebar.caption(str(report_path))

    report_type = report.get("report_type")

    if report_type == "single_scenario_live_pilot":
        render_live_dashboard(report)

    elif report_type == "bulk_live_evaluation":
        render_bulk_live_dashboard(report)

    elif report_type == "ai_evaluation_report":
        render_mock_dashboard(report)

    else:
        st.error(f"Unsupported report type: {report_type}")


if __name__ == "__main__":
    main()


