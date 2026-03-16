import streamlit as st
import pandas as pd
import numpy as np
import os
from config import UPLOAD_DIR

st.title("Upload Data")

# -----------------------------
# Data Cleaning Function
# -----------------------------
def clean_data(df):

    report = {}

    # Remove duplicates
    before = len(df)
    df = df.drop_duplicates()
    report["duplicates_removed"] = before - len(df)

    # Missing values
    missing_before = df.isnull().sum().sum()

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df[col] = df[col].fillna(df[col].median())

    missing_after = df.isnull().sum().sum()

    report["missing_before"] = missing_before
    report["missing_after"] = missing_after

    # Remove outliers using IQR
    numeric_cols = df.select_dtypes(include=np.number).columns

    rows_before = len(df)

    for col in numeric_cols:

        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df = df[(df[col] >= lower) & (df[col] <= upper)]

    rows_after = len(df)

    report["outliers_removed"] = rows_before - rows_after

    return df, report


# -----------------------------
# File Upload
# -----------------------------
file = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])

if file:

    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    st.subheader("Raw Data Preview")
    st.dataframe(df.head())

    # -----------------------------
    # Clean Data Button
    # -----------------------------
    if st.button("Clean Data"):

        clean_df, report = clean_data(df)

        st.subheader("Cleaning Report")

        st.write("Duplicates Removed:", report["duplicates_removed"])
        st.write("Missing Values Before:", report["missing_before"])
        st.write("Missing Values After:", report["missing_after"])
        st.write("Outliers Removed:", report["outliers_removed"])

        st.subheader("Cleaned Data Preview")
        st.dataframe(clean_df.head())

        st.subheader("Dataset Statistics")
        st.write(clean_df.describe())

        # Store in session
        st.session_state["df"] = clean_df

        # -----------------------------
        # Save to user folder
        # -----------------------------
        if "user_id" in st.session_state:

            user_id = st.session_state["user_id"]

            user_path = f"{UPLOAD_DIR}/{user_id}/reports"
            os.makedirs(user_path, exist_ok=True)

            save_path = f"{user_path}/cleaned_data.csv"

            clean_df.to_csv(save_path, index=False)

            st.success(f"Cleaned file saved to {save_path}")

        else:
            st.warning("User not logged in. File not saved.")