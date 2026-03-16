from prophet import Prophet
import pandas as pd

class ForecastEngine:

    def __init__(self, df, date_col, value_col):

        self.df = df[[date_col, value_col]]

        self.df.columns = ["ds","y"]

    def forecast(self, periods=30):

        model = Prophet()

        model.fit(self.df)

        future = model.make_future_dataframe(periods=periods)

        forecast = model.predict(future)

        return forecast