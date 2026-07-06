import pandas as pd
import streamlit as st

from src.financial_fraud.dashboard_data import load_dashboard_dataset

st.title("Financial Fraud Detection")
st.caption("Transaction-level risk scoring and investigation dashboard")

df, dashboard_meta = load_dashboard_dataset(n_samples=500, seed=42)

if dashboard_meta["mode"] == "fallback":
	st.warning(
		"Model artifacts were not found. Showing synthetic prototype scoring. "
		"Run `python tasks.py train-fraud` to enable model-backed inference."
	)

risk_band_options = sorted(df["risk_band"].dropna().unique().tolist())
selected_risk_bands = st.multiselect(
	"Risk bands",
	options=risk_band_options,
	default=risk_band_options,
)
min_risk_score = st.slider("Minimum risk score", 0.0, 1.0, 0.4, 0.01)

filtered_df = df[
	(df["risk_band"].isin(selected_risk_bands))
	& (df["risk_score"] >= min_risk_score)
].copy()

if filtered_df.empty:
	st.info("No transactions match the selected filters.")
	st.stop()

high_risk = filtered_df[filtered_df["risk_band"] == "High"]

c1, c2, c3 = st.columns(3)
c1.metric("Transactions", len(filtered_df))
c2.metric("High Risk", len(high_risk))
c3.metric("Average Risk Score", round(filtered_df["risk_score"].mean(), 3))

st.subheader("Risk Feed")
risk_feed_columns = [
	"transaction_id",
	"risk_score",
	"risk_band",
	"confidence",
	"amount",
	"hour",
	"distance_from_home",
	"prior_declines",
	"foreign_transaction",
]
st.dataframe(
	filtered_df.sort_values("risk_score", ascending=False)[risk_feed_columns].head(50),
	use_container_width=True,
)

st.subheader("Risk Distribution")
st.bar_chart(filtered_df["risk_band"].value_counts())

st.subheader("Case Detail")
transaction_ids = filtered_df["transaction_id"].tolist()
selected_transaction_id = st.selectbox(
	"Select transaction",
	options=transaction_ids,
)
selected_case = filtered_df[filtered_df["transaction_id"] == selected_transaction_id].iloc[0]

case_col1, case_col2, case_col3 = st.columns(3)
case_col1.metric("Case Risk Score", round(float(selected_case["risk_score"]), 4))
case_col2.metric("Risk Band", str(selected_case["risk_band"]))
case_col3.metric("Confidence", round(float(selected_case["confidence"]), 4))

st.write("Explanation")
st.info(str(selected_case["explanation"]))

top_factors = selected_case["top_factors"]
if isinstance(top_factors, list) and top_factors:
	factor_frame = pd.DataFrame(top_factors)
	st.write("Top Factors")
	st.dataframe(factor_frame, use_container_width=True)
	st.bar_chart(factor_frame.set_index("feature")["impact"])

with st.expander("Model Metadata", expanded=False):
	if dashboard_meta["mode"] == "model" and dashboard_meta["model_metadata"] is not None:
		st.json(dashboard_meta["model_metadata"])
	else:
		st.write("Model metadata unavailable in fallback mode.")
		if dashboard_meta["warning"]:
			st.caption(dashboard_meta["warning"])
