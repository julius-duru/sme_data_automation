import streamlit as st
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import base64

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from config import UPLOAD_DIR

st.title("AI Analytics Report Generator")

# ---------------------------------------
# Check login
# ---------------------------------------
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

user_id = st.session_state["user_id"]

report_dir = f"{UPLOAD_DIR}/{user_id}/reports"
os.makedirs(report_dir, exist_ok=True)

file_path = f"{report_dir}/cleaned_data.csv"

if not os.path.exists(file_path):
    st.error("Cleaned dataset not found.")
    st.stop()

df = pd.read_csv(file_path)

st.subheader("Dataset Loaded")

# ---------------------------------------
# Dataset Summary
# ---------------------------------------
summary = df.describe().to_html()

rows = df.shape[0]
cols = df.shape[1]

numeric_cols = df.select_dtypes(include=np.number).columns
cat_cols = df.select_dtypes(include="object").columns

# ---------------------------------------
# Generate Visualizations
# ---------------------------------------
chart_paths = []

def save_chart(fig,name):
    path = f"{report_dir}/{name}.png"
    fig.savefig(path)
    chart_paths.append(path)
    plt.close(fig)

# Line chart
if len(numeric_cols) >= 2:
    fig,ax = plt.subplots()
    ax.plot(df[numeric_cols[0]],df[numeric_cols[1]])
    ax.set_title("Line Trend")
    save_chart(fig,"line_chart")

# Bar chart
if len(cat_cols) > 0:
    fig,ax = plt.subplots()
    df[cat_cols[0]].value_counts().head(10).plot(kind="bar",ax=ax)
    ax.set_title("Category Distribution")
    save_chart(fig,"bar_chart")

# Scatter
if len(numeric_cols) >= 2:
    fig,ax = plt.subplots()
    ax.scatter(df[numeric_cols[0]],df[numeric_cols[1]])
    ax.set_title("Scatter Relationship")
    save_chart(fig,"scatter")

# Pie
if len(cat_cols) > 0:
    fig,ax = plt.subplots()
    df[cat_cols[0]].value_counts().head(5).plot(kind="pie",autopct='%1.1f%%')
    ax.set_ylabel("")
    ax.set_title("Category Share")
    save_chart(fig,"pie")

# ---------------------------------------
# KPI Metrics
# ---------------------------------------
kpi_html = f"""
<ul>
<li>Total Rows: {rows}</li>
<li>Total Columns: {cols}</li>
<li>Numeric Features: {len(numeric_cols)}</li>
<li>Categorical Features: {len(cat_cols)}</li>
</ul>
"""

# ---------------------------------------
# Prediction (Top correlated features)
# ---------------------------------------
prediction_text = "Prediction not generated"

if len(numeric_cols) >= 2:

    corr = df[numeric_cols].corr().abs()

    corr_pairs = (
        corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
        .stack()
        .sort_values(ascending=False)
    )

    feature_x = corr_pairs.index[0][0]
    feature_y = corr_pairs.index[0][1]

    X = df[[feature_x]]
    y = df[feature_y]

    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

    model = LinearRegression()
    model.fit(X_train,y_train)

    r2 = model.score(X_test,y_test)

    prediction_text = f"""
    Best correlated features detected: {feature_x} → {feature_y}
    Model used: Linear Regression
    Model accuracy (R²): {round(r2,3)}
    """

# ---------------------------------------
# Forecast Insight
# ---------------------------------------
forecast_text = "Forecast insights unavailable"

date_cols = df.select_dtypes(include="datetime")

if len(numeric_cols) >= 1:

    target = numeric_cols[0]

    trend = df[target].iloc[-1] - df[target].iloc[0]

    if trend > 0:
        direction = "increasing"
    else:
        direction = "declining"

    forecast_text = f"""
    Trend analysis indicates {target} is {direction} over time.
    If this trend continues, future values may follow the same direction.
    """

# ---------------------------------------
# Convert chart paths to HTML
# ---------------------------------------
charts_html = ""

for path in chart_paths:
    with open(path,"rb") as img:
        b64 = base64.b64encode(img.read()).decode()

    charts_html += f'<img src="data:image/png;base64,{b64}" width="600"><br><br>'

# ---------------------------------------
# HTML Report Template
# ---------------------------------------
html_report = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>AI Analytics Report</title>

<style>
body {{
    font-family: Arial;
    margin: 40px;
}}

h1 {{
    color: #2c3e50;
}}

img {{
    margin-bottom: 25px;
}}
</style>

</head>

<body>

<h1>AI Business Intelligence Report</h1>

<h2>Dataset Summary</h2>
{summary}

<h2>KPI Dashboard</h2>
{kpi_html}

<h2>Visualizations</h2>
{charts_html}

<h2>Prediction Insights</h2>
<p>{prediction_text}</p>

<h2>Forecast Insights</h2>
<p>{forecast_text}</p>

</body>
</html>
"""

# ---------------------------------------
# Save HTML safely using UTF-8 encoding
# ---------------------------------------
html_path = f"{report_dir}/report.html"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_report)

st.success("HTML Report Generated Successfully")

# ---------------------------------------
# Generate PDF (optional)
# ---------------------------------------
try:
    import pdfkit

    pdf_path = f"{report_dir}/report.pdf"

    pdfkit.from_file(html_path, pdf_path)

    st.success("PDF Report Generated Successfully")

except Exception as e:
    st.warning("PDF generation requires wkhtmltopdf installed")

# ---------------------------------------
# PDF Export
# ---------------------------------------
try:
    import pdfkit

    pdf_path = f"{report_dir}/report.pdf"

    pdfkit.from_file(html_path,pdf_path)

    st.success("PDF Report Generated")

except:
    st.warning("Install pdfkit and wkhtmltopdf to enable PDF export")

# ---------------------------------------
# Download Links
# ---------------------------------------
st.subheader("Download Report")

with open(html_path,"rb") as f:
    st.download_button(
        "Download HTML Report",
        f,
        file_name="report.html"
    )

if os.path.exists(f"{report_dir}/report.pdf"):
    with open(f"{report_dir}/report.pdf","rb") as f:
        st.download_button(
            "Download PDF Report",
            f,
            file_name="report.pdf"
        )