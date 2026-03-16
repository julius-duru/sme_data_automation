import streamlit as st
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

from config import UPLOAD_DIR

st.title("AI Predictions Engine")

# --------------------------------
# Check Login
# --------------------------------
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

user_id = st.session_state["user_id"]

file_path = f"{UPLOAD_DIR}/{user_id}/reports/cleaned_data.csv"

# --------------------------------
# Load Dataset
# --------------------------------
if not os.path.exists(file_path):
    st.error("Cleaned dataset not found. Upload and clean data first.")
    st.stop()

df = pd.read_csv(file_path)

st.subheader("Dataset Preview")
st.dataframe(df.head())

# --------------------------------
# Correlation Analysis
# --------------------------------
numeric_df = df.select_dtypes(include=np.number)

if numeric_df.shape[1] < 2:
    st.error("Not enough numeric features for predictions.")
    st.stop()

corr_matrix = numeric_df.corr().abs()

# Remove self correlations
corr_pairs = (
    corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
    .stack()
    .sort_values(ascending=False)
)

top_pairs = corr_pairs.head(5)

st.subheader("Top Correlated Feature Pairs")

pairs_df = pd.DataFrame(top_pairs).reset_index()
pairs_df.columns = ["Feature 1", "Feature 2", "Correlation"]

st.dataframe(pairs_df)

# --------------------------------
# Select Pair for Prediction
# --------------------------------
pair_choice = st.selectbox(
    "Select Feature Pair for Prediction",
    pairs_df.index
)

feature_x = pairs_df.loc[pair_choice, "Feature 1"]
feature_y = pairs_df.loc[pair_choice, "Feature 2"]

st.write(f"Predicting **{feature_y}** using **{feature_x}**")

# --------------------------------
# Prepare Data
# --------------------------------
X = df[[feature_x]]
y = df[feature_y]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------
# Train Model
# --------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# --------------------------------
# Evaluation Metrics
# --------------------------------
st.subheader("Model Evaluation")

col1, col2, col3 = st.columns(3)

col1.metric("R² Score", round(r2_score(y_test, y_pred), 3))
col2.metric("MAE", round(mean_absolute_error(y_test, y_pred), 3))
col3.metric("MSE", round(mean_squared_error(y_test, y_pred), 3))

# --------------------------------
# Plot Actual vs Predicted
# --------------------------------
st.subheader("Actual vs Predicted")

fig, ax = plt.subplots()

ax.scatter(y_test, y_pred)

ax.set_xlabel("Actual Values")
ax.set_ylabel("Predicted Values")

ax.set_title("Actual vs Predicted")

st.pyplot(fig)

# --------------------------------
# User Prediction Input
# --------------------------------
st.subheader("Make a Prediction")

input_value = st.number_input(f"Enter {feature_x}")

if st.button("Predict"):

    prediction = model.predict([[input_value]])

    st.success(f"Predicted {feature_y}: {round(prediction[0],2)}")