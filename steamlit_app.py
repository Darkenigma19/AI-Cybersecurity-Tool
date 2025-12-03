import streamlit as st
from app.utils import capture_packets , predict_intrusions

st.set_page_config(page_title="AI Cybersecurity Tool", layout="wide")

st.title("AI-Powered Cybersecurity Intrusion Detection System")
st.markdown("""
This application captures network packets and uses AI models to detect potential intrusions in real-time.
""")

df = capture_packets(limit=150)
result = predict_intrusions(df)

attack_df = result[result['is_attack'] == 1]
col1 ,col2 = st.columns(2)
col1.metric("Total Packets Captured", len(df))
col2.metric("Total Intrusions Detected", len(attack_df))

st.subheader("Suspicious Packets Detected")
st.dataframe(attack_df)

st.line_chart(data=result[['length']])

