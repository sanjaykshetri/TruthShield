import streamlit as st

st.title("Fake Review Detection")
st.caption("NLP and behavioral analytics for review trust scoring")

st.info(
    "This module will classify reviews as likely authentic or deceptive using text "
    "features, metadata, and behavioral signals."
)

st.markdown(
    """
Planned features:
- Review text classifier
- Sentiment and readability features
- Reviewer behavior signals
- Product-level suspicious activity summary
- Explanation of suspicious words or patterns
"""
)
