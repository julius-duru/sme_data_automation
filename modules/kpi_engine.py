class KPIEngine:

    def __init__(self, df):
        self.df = df

    def retail_kpis(self):

        kpis = {}

        if "sales" in self.df.columns:

            kpis["Total Sales"] = self.df["sales"].sum()

            kpis["Average Sales"] = self.df["sales"].mean()

            kpis["Sales Growth"] = self.df["sales"].pct_change().mean()

        return kpis

    def manufacturing_kpis(self):

        kpis = {}

        if "production" in self.df.columns:

            kpis["Total Production"] = self.df["production"].sum()

        return kpis

    def service_kpis(self):

        kpis = {}

        if "revenue" in self.df.columns:

            kpis["Total Revenue"] = self.df["revenue"].sum()

        return kpis