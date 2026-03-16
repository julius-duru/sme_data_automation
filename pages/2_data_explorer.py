import streamlit as st
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from config import UPLOAD_DIR

st.title("AI Data Explorer")

# -----------------------------
# Check Login
# -----------------------------
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

user_id = st.session_state["user_id"]

file_path = f"{UPLOAD_DIR}/{user_id}/reports/cleaned_data.csv"

# -----------------------------
# Load Cleaned Dataset
# -----------------------------
if not os.path.exists(file_path):

    st.error("Cleaned dataset not found. Please upload and clean data first.")
    st.stop()

df = pd.read_csv(file_path)

st.subheader("Dataset Preview")
st.dataframe(df.head())

# -----------------------------
# Dataset Overview
# -----------------------------
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", df.isnull().sum().sum())

st.write("### Column Data Types")
st.write(df.dtypes)

# -----------------------------
# Statistical Summary
# -----------------------------
st.subheader("Statistical Summary")

st.write(df.describe())

# -----------------------------
# Correlation Analysis
# -----------------------------
st.subheader("Correlation Matrix")

numeric_df = df.select_dtypes(include=np.number)

if numeric_df.shape[1] > 1:

    corr = numeric_df.corr()

    fig, ax = plt.subplots()

    cax = ax.matshow(corr)
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.columns)), corr.columns)

    fig.colorbar(cax)

    st.pyplot(fig)

else:
    st.info("Not enough numeric columns for correlation analysis.")

# -----------------------------
# Target Variable Selection
# -----------------------------
st.subheader("Target Variable Selection")

target = st.selectbox("Select Target Variable", df.columns)

if target:

    unique_values = df[target].nunique()

    st.write("Unique Values:", unique_values)

    # -----------------------------
    # Determine Problem Type
    # -----------------------------
    st.subheader("Detected Problem Type")

    if df[target].dtype == "object":

        problem_type = "Classification"

    elif unique_values <= 10:

        problem_type = "Classification"

    else:

        problem_type = "Regression"

    st.success(f"Detected Problem Type: {problem_type}")

# -----------------------------
# Model Recommendations
# -----------------------------
st.subheader("Recommended Models")

if problem_type == "Regression":

    models = [
        "Linear Regression",
        "Ridge Regression",
        "Lasso Regression",
        "Random Forest Regressor",
        "Gradient Boosting Regressor",
        "XGBoost Regressor"
    ]

else:

    models = [
        "Logistic Regression",
        "Decision Tree Classifier",
        "Random Forest Classifier",
        "Gradient Boosting Classifier",
        "XGBoost Classifier",
        "Support Vector Machine"
    ]

st.write(models)

# -----------------------------
# Evaluation Metrics
# -----------------------------
st.subheader("Recommended Evaluation Metrics")

if problem_type == "Regression":

    metrics = [
        "Mean Absolute Error (MAE)",
        "Mean Squared Error (MSE)",
        "Root Mean Squared Error (RMSE)",
        "R² Score",
        "Adjusted R²"
    ]

else:

    metrics = [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "ROC AUC",
        "Confusion Matrix"
    ]

st.write(metrics)

# -----------------------------
# Feature Importance Suggestions
# -----------------------------
st.subheader("Feature Exploration Suggestions")

st.write("""
Recommended analysis steps:

• Feature correlation with target  
• Feature importance using Random Forest  
• Check multicollinearity (VIF)  
• Feature distribution analysis  
• Feature scaling (StandardScaler / MinMaxScaler)  
• Encoding categorical variables  
• Train/Test split (80/20)  
""")

# -----------------------------
# Distribution Explorer
# -----------------------------
st.subheader("Feature Distribution")

column = st.selectbox("Select Feature", df.columns)

fig, ax = plt.subplots()

ax.hist(df[column], bins=30)

ax.set_title(column)

st.pyplot(fig)