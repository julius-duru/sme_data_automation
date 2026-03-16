import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb


def run_models(df):

    target = st.selectbox("Select Target", df.columns)

    X = df.drop(columns=[target])
    y = df[target]

    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

    models = {

        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(),
        "XGBoost": xgb.XGBRegressor()

    }

    results = {}

    for name,model in models.items():

        model.fit(X_train,y_train)

        preds = model.predict(X_test)

        score = r2_score(y_test,preds)

        results[name] = score

    st.write(results)