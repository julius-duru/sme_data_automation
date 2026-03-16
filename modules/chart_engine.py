import streamlit as st
import pandas as pd
import os

def upload_file(user_id):

    file = st.file_uploader("Upload CSV or Excel", type=["csv","xlsx"])

    if file:

        path = f"users/{user_id}/uploads/{file.name}"

        with open(path,"wb") as f:
            f.write(file.getbuffer())

        if file.name.endswith(".csv"):
            df = pd.read_csv(file)

        else:
            df = pd.read_excel(file)

        st.write("Preview")
        st.dataframe(df.head(10))

        return df