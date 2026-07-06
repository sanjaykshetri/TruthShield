import streamlit as st

st.title("About TrustShield")
st.caption("Portfolio case study and project thesis")

st.markdown(
    """
TrustShield is an explainable AI platform for trust and risk analytics. The project
demonstrates how a single product can combine classical machine learning, NLP,
anomaly detection, model explainability, and analyst-friendly dashboard design.

## What the platform shows

- A modular architecture for independent risk engines
- A standardized risk contract for consistent downstream consumption
- A fraud workflow that supports training, inference, monitoring, and reporting
- A product narrative that is suitable for interviews and portfolio reviews

## Current v1 focus

1. Financial Fraud Detection as the flagship module
2. Shared infrastructure for scoring, monitoring, and documentation
3. Reproducible local execution via Streamlit and Docker
4. Clear release packaging for public portfolio presentation

## Suggested talking points

- Why standardization matters across risk engines
- How explainability turns a model into an analyst tool
- How monitoring and drift checks support responsible deployment
- How this repository can be extended to reviews and misinformation next
"""
)

st.markdown("---")
st.write(
    "Built as a portfolio-grade demonstration of trustworthy AI system design, "
    "not just a notebook prototype."
)
