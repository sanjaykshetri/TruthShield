import pandas as pd
import streamlit as st

from src.financial_fraud.monitoring import (
    build_confusion_matrix_frame,
    build_distribution_frame,
    build_drift_summary,
    build_monitoring_dataset,
    build_pr_curve_frame,
    build_roc_curve_frame,
    load_metrics_snapshot,
)

st.title("Model Monitoring")
st.caption("Fraud model quality, prediction behavior, and drift indicators")

metrics_snapshot = load_metrics_snapshot()
baseline_df, current_df, monitor_meta = build_monitoring_dataset()

if monitor_meta["mode"] == "fallback":
    st.warning(
        "Monitoring is running in fallback mode because model artifacts were not found. "
        "Run `python tasks.py train-fraud` for model-backed monitoring."
    )

metric_col1, metric_col2, metric_col3 = st.columns(3)
if metrics_snapshot:
    metric_col1.metric("PR-AUC (saved)", metrics_snapshot.get("precision_recall_auc", "N/A"))
    metric_col2.metric("ROC-AUC (saved)", metrics_snapshot.get("roc_auc", "N/A"))
else:
    metric_col1.metric("PR-AUC (saved)", "N/A")
    metric_col2.metric("ROC-AUC (saved)", "N/A")

metric_col3.metric("Current Samples", len(current_df))

st.subheader("Confusion Matrix (Current Window)")
confusion_frame = build_confusion_matrix_frame(current_df)
st.dataframe(confusion_frame, use_container_width=True)

st.subheader("Precision-Recall Curve")
pr_curve = build_pr_curve_frame(current_df)
st.line_chart(pr_curve.set_index("recall")["precision"])

st.subheader("ROC Curve")
roc_curve = build_roc_curve_frame(current_df)
st.line_chart(roc_curve.set_index("false_positive_rate")["true_positive_rate"])

st.subheader("Risk Score Distribution")
baseline_distribution = build_distribution_frame(baseline_df).rename(columns={"count": "baseline"})
current_distribution = build_distribution_frame(current_df).rename(columns={"count": "current"})
distribution = baseline_distribution.merge(current_distribution, on="bin", how="outer").fillna(0)
distribution_chart = distribution.set_index("bin")[["baseline", "current"]]
st.bar_chart(distribution_chart)

st.subheader("Drift Summary")
drift_summary = build_drift_summary(baseline_df, current_df)

feature_shift_rows = []
for feature_name, values in drift_summary["feature_mean_shift"].items():
    feature_shift_rows.append(
        {
            "feature": feature_name,
            "baseline_mean": values["baseline_mean"],
            "current_mean": values["current_mean"],
            "percent_shift": values["percent_shift"],
        }
    )

feature_shift_df = pd.DataFrame(feature_shift_rows)
st.dataframe(feature_shift_df, use_container_width=True)

with st.expander("Risk Band Distribution Shift", expanded=False):
    st.json(drift_summary["risk_band_distribution"])

with st.expander("Monitoring Metadata", expanded=False):
    st.json(monitor_meta)
