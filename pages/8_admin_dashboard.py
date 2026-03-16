import streamlit as st
import pandas as pd
import numpy as np
import os
from config import UPLOAD_DIR
import matplotlib.pyplot as plt

st.title("Admin Dashboard - AI BI Platform")

# -------------------------
# Check Login
# -------------------------
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

user_id = st.session_state["user_id"]
user_folder = f"{UPLOAD_DIR}/{user_id}/reports"

# -------------------------
# Load Cleaned Data
# -------------------------
cleaned_file = os.path.join(user_folder, "cleaned_data.csv")
if not os.path.exists(cleaned_file):
    st.error("Cleaned dataset not found. Upload and clean data first.")
    st.stop()

df = pd.read_csv(cleaned_file)

# -------------------------
# Executive Summary
# -------------------------
st.subheader("Executive Summary")
numeric_cols = df.select_dtypes(include=np.number).columns
total_rows, total_cols = df.shape
missing = df.isnull().sum().sum()
summary_text = f"""
Total Records: {total_rows}  
Total Features: {total_cols}  
Numeric Features: {len(numeric_cols)}  
Missing Values: {missing}  
Average of Numeric Columns:  
"""
summary_text += "<br>".join([f"{col}: {df[col].mean():.2f}" for col in numeric_cols])
st.markdown(summary_text, unsafe_allow_html=True)

# -------------------------
# Key Insights
# -------------------------
st.subheader("Key Insights")

# Top 3 correlations
if len(numeric_cols) >= 2:
    corr = df[numeric_cols].corr().abs()
    corr_pairs = (
        corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
        .stack()
        .sort_values(ascending=False)
    )
    top_corr = corr_pairs.head(3)
    insights = []
    for (f1, f2), val in top_corr.items():
        insights.append(f"**{f1} ↔ {f2}** correlation: {val:.2f}")
    st.markdown("<br>".join(insights), unsafe_allow_html=True)

# -------------------------
# Risk Alerts
# -------------------------
st.subheader("Risk Alerts")
alerts = []
for col in numeric_cols:
    if df[col].isnull().sum() > 0:
        alerts.append(f"Missing values detected in {col}")
    if (df[col] < 0).any():
        alerts.append(f"Negative values detected in {col}")
if alerts:
    for a in alerts:
        st.warning(a)
else:
    st.success("No immediate risks detected.")

# -------------------------
# Opportunity Detection
# -------------------------
st.subheader("Opportunity Detection")
opportunities = []
# Detect features with high positive growth trend
for col in numeric_cols:
    trend = df[col].iloc[-1] - df[col].iloc[0]
    if trend > 0.1 * df[col].iloc[0]:  # more than 10% growth
        opportunities.append(f"{col} shows upward trend; potential growth area.")
if opportunities:
    for o in opportunities:
        st.success(o)
else:
    st.info("No significant opportunities detected.")

# -------------------------
# Strategic Recommendations
# -------------------------
st.subheader("Strategic Recommendations")
recommendations = []
if alerts:
    recommendations.append("Investigate and handle missing/negative values before analysis.")
if opportunities:
    recommendations.append("Focus on features with positive trends to maximize ROI.")
if len(top_corr) > 0:
    recommendations.append("Leverage correlated features for predictive modeling or forecasting.")
if not recommendations:
    recommendations.append("Maintain current strategy; no urgent actions required.")

for rec in recommendations:
    st.info(rec)

# -------------------------
# KPI Visualization
# -------------------------
st.subheader("KPI Dashboard Visualization")
fig, ax = plt.subplots(figsize=(10,5))

if len(numeric_cols) >= 3:
    df[numeric_cols[:3]].mean().plot(kind="bar", ax=ax, color=["#1f77b4","#ff7f0e","#2ca02c"])
    ax.set_ylabel("Average Value")
    ax.set_title("Top 3 Numeric Feature Averages")
    st.pyplot(fig)