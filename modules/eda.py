import streamlit as st
import plotly.express as px


def generate_eda(df):

    st.subheader("Summary Statistics")

    st.dataframe(df.describe())

    numeric = df.select_dtypes(include="number").columns

    if len(numeric) > 0:

        col = st.selectbox("Select Column", numeric)

        fig = px.histogram(df, x=col)

        st.plotly_chart(fig)

        st.write(f"Distribution of {col}")