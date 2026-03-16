import pandas as pd
import plotly.express as px
import streamlit as st


class AutoEDA:

    def __init__(self, df):
        self.df = df

    def summary_stats(self):

        st.subheader("Summary Statistics")
        st.dataframe(self.df.describe())

    def correlation_matrix(self):

        numeric = self.df.select_dtypes(include="number")

        fig = px.imshow(numeric.corr())

        st.plotly_chart(fig)

    def auto_charts(self):

        numeric = self.df.select_dtypes(include="number").columns
        categorical = self.df.select_dtypes(include="object").columns

        for col in numeric:

            fig = px.histogram(self.df, x=col)

            st.plotly_chart(fig)

        for col in categorical:

            fig = px.bar(self.df[col].value_counts())

            st.plotly_chart(fig)