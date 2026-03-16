import pandas as pd

def retail_kpis(df):

    kpis = {}

    if "sales" in df.columns:

        kpis["Total Sales"] = df["sales"].sum()

        kpis["Average Sales"] = df["sales"].mean()

    return kpis


def manufacturing_kpis(df):

    kpis = {}

    if "production" in df.columns:

        kpis["Total Production"] = df["production"].sum()

    return kpis


def service_kpis(df):

    kpis = {}

    if "revenue" in df.columns:

        kpis["Total Revenue"] = df["revenue"].sum()

    return kpis