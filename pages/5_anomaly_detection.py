import streamlit as st
from modules.anomaly_detection import AnomalyDetector

st.title("Anomaly Detection")

df = st.session_state["df"]

detector = AnomalyDetector(df)

anomalies = detector.detect()

st.write(anomalies)