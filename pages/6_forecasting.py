import streamlit as st
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

from config import UPLOAD_DIR

st.title("AI Forecasting Engine")

# --------------------------------------------------
# Check login
# --------------------------------------------------
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

user_id = st.session_state["user_id"]

file_path = f"{UPLOAD_DIR}/{user_id}/reports/cleaned_data.csv"

if not os.path.exists(file_path):
    st.error("Cleaned dataset not found. Upload and clean data first.")
    st.stop()

df = pd.read_csv(file_path)

st.subheader("Dataset Preview")
st.dataframe(df.head())

# --------------------------------------------------
# Select date column
# --------------------------------------------------
date_col = st.selectbox("Select Date Column", df.columns)

df[date_col] = pd.to_datetime(df[date_col])
df = df.sort_values(date_col)

# --------------------------------------------------
# Select Forecast Target
# --------------------------------------------------
numeric_cols = df.select_dtypes(include=np.number).columns

target = st.selectbox(
    "Select Forecast Target (Sales / Revenue / Demand)",
    numeric_cols
)

# --------------------------------------------------
# Detect best correlated feature
# --------------------------------------------------
corr_matrix = df[numeric_cols].corr().abs()

corr_target = corr_matrix[target].sort_values(ascending=False)

best_feature = corr_target.index[1]

st.write(f"Best correlated feature with **{target}**: **{best_feature}**")

# --------------------------------------------------
# Create time index
# --------------------------------------------------
df["time_index"] = np.arange(len(df))

X = df[["time_index", best_feature]]
y = df[target]

# --------------------------------------------------
# Train model
# --------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

model = LinearRegression()

model.fit(X_train, y_train)

pred = model.predict(X_test)

# --------------------------------------------------
# Model accuracy
# --------------------------------------------------
mse = mean_squared_error(y_test, pred)
rmse = np.sqrt(mse)

st.subheader("Model Accuracy")

st.metric("RMSE", round(rmse, 2))

# --------------------------------------------------
# Forecast future
# --------------------------------------------------
forecast_period = st.slider("Forecast Periods", 5, 90, 30)

future_time = np.arange(len(df), len(df) + forecast_period)

future_feature = np.repeat(df[best_feature].mean(), forecast_period)

future_X = pd.DataFrame({
    "time_index": future_time,
    best_feature: future_feature
})

forecast_values = model.predict(future_X)

# --------------------------------------------------
# Confidence intervals
# --------------------------------------------------
std_dev = np.std(pred - y_test)

upper = forecast_values + 1.96 * std_dev
lower = forecast_values - 1.96 * std_dev

future_dates = pd.date_range(
    start=df[date_col].max(),
    periods=forecast_period + 1,
    freq="D"
)[1:]

forecast_df = pd.DataFrame({
    date_col: future_dates,
    "forecast": forecast_values,
    "upper_bound": upper,
    "lower_bound": lower
})

st.subheader("Forecast Results")

st.dataframe(forecast_df)

# --------------------------------------------------
# Forecast Visualization
# --------------------------------------------------
st.subheader("Forecast Visualization")

fig, ax = plt.subplots()

ax.plot(df[date_col], df[target], label="Historical")

ax.plot(
    forecast_df[date_col],
    forecast_df["forecast"],
    label="Forecast",
    color="green"
)

ax.fill_between(
    forecast_df[date_col],
    forecast_df["lower_bound"],
    forecast_df["upper_bound"],
    alpha=0.3,
    label="Confidence Interval"
)

ax.legend()

ax.set_title(f"{target} Forecast")

st.pyplot(fig)

# --------------------------------------------------
# Trend Analysis
# --------------------------------------------------
st.subheader("Trend Analysis")

trend_change = forecast_df["forecast"].iloc[-1] - df[target].iloc[-1]

if trend_change > 0:

    st.success(f"{target} is expected to grow over the forecast period.")

    st.write("Possible business implications:")
    st.write("- Increased demand expected")
    st.write("- Inventory expansion recommended")
    st.write("- Revenue growth opportunity")

else:

    st.warning(f"{target} may decline during the forecast period.")

    st.write("Possible business implications:")
    st.write("- Demand may decrease")
    st.write("- Review pricing or marketing strategy")

# --------------------------------------------------
# Business Interpretation
# --------------------------------------------------
st.subheader("Business Insights")

st.write(f"""
• **Sales Forecasting:** Predict future sales volume.

• **Revenue Forecasting:** Estimate expected revenue trends.

• **Demand Prediction:** Identify upcoming demand patterns.

• **Trend Analysis:** Detect long-term upward or downward movements.

Forecast includes **95% confidence intervals** to quantify uncertainty.
""")