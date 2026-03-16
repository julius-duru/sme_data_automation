import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random
import os
from config import UPLOAD_DIR

st.title("AI KPI Dashboard")

# ------------------------------
# Check login
# ------------------------------
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

user_id = st.session_state["user_id"]

file_path = f"{UPLOAD_DIR}/{user_id}/reports/cleaned_data.csv"

# ------------------------------
# Load dataset
# ------------------------------
if not os.path.exists(file_path):
    st.error("Cleaned dataset not found. Please upload and clean data first.")
    st.stop()

df = pd.read_csv(file_path)

st.subheader("Dataset Preview")
st.dataframe(df.head())

# ------------------------------
# KPI Metrics
# ------------------------------
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", df.isnull().sum().sum())

# ------------------------------
# Identify column types
# ------------------------------
numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
categorical_cols = df.select_dtypes(include="object").columns.tolist()

# ------------------------------
# Visualization Functions
# ------------------------------

def histogram():
    col = random.choice(numeric_cols)
    fig, ax = plt.subplots()
    ax.hist(df[col], bins=30)
    ax.set_title(f"Distribution of {col}")
    st.pyplot(fig)


def bar_chart():
    if categorical_cols:
        cat = random.choice(categorical_cols)
        counts = df[cat].value_counts().head(10)

        fig, ax = plt.subplots()
        counts.plot(kind="bar", ax=ax)
        ax.set_title(f"Top Categories in {cat}")
        st.pyplot(fig)


def scatter_plot():
    if len(numeric_cols) >= 2:
        x, y = random.sample(numeric_cols, 2)

        fig, ax = plt.subplots()
        ax.scatter(df[x], df[y])
        ax.set_xlabel(x)
        ax.set_ylabel(y)
        ax.set_title(f"{x} vs {y}")
        st.pyplot(fig)


def box_plot():
    col = random.choice(numeric_cols)

    fig, ax = plt.subplots()
    ax.boxplot(df[col])
    ax.set_title(f"Boxplot of {col}")
    st.pyplot(fig)


def correlation_heatmap():
    if len(numeric_cols) >= 2:
        corr = df[numeric_cols].corr()

        fig, ax = plt.subplots()

        cax = ax.matshow(corr)

        plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
        plt.yticks(range(len(corr.columns)), corr.columns)

        fig.colorbar(cax)

        ax.set_title("Correlation Heatmap", pad=20)

        st.pyplot(fig)


# ------------------------------
# Visualization Pool
# ------------------------------
viz_functions = [
    histogram,
    bar_chart,
    scatter_plot,
    box_plot,
    correlation_heatmap
]

# Randomly select 5
selected_viz = random.sample(viz_functions, 5)

st.subheader("AI Generated Insights")

for viz in selected_viz:
    viz()