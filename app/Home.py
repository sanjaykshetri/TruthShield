import streamlit as st

st.set_page_config(page_title="TrustShield", page_icon="🛡️", layout="wide")

st.title("🛡️ TrustShield")
st.subheader("AI Platform for Trust & Risk Analytics")

st.markdown(
    """
TrustShield is a unified analytics platform for detecting and explaining risk across three domains:

- **Financial Fraud Detection**: suspicious transactions and fraud risk scoring
- **Fake Review Detection**: deceptive review and marketplace trust signals
- **Misinformation Detection**: misleading content and source-level risk

The common theme: helping analysts decide what to trust.
"""
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Financial Fraud", "MVP", "Phase 1")
with col2:
    st.metric("Fake Reviews", "Planned", "Phase 2")
with col3:
    st.metric("Misinformation", "Planned", "Phase 3")

st.markdown("---")
st.markdown("### Portfolio Thesis")
st.write(
    "This project demonstrates machine learning, NLP, anomaly detection, "
    "model evaluation, explainability, and dashboard development in a single coherent "
    "product."
)
