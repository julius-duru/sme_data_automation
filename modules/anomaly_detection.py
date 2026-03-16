from sklearn.ensemble import IsolationForest
import pandas as pd

class AnomalyDetector:

    def __init__(self, df):

        self.df = df

    def detect(self):

        numeric = self.df.select_dtypes(include="number")

        model = IsolationForest(contamination=0.05)

        preds = model.fit_predict(numeric)

        self.df["anomaly"] = preds

        anomalies = self.df[self.df["anomaly"] == -1]

        return anomalies