from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb

class PredictionEngine:

    def __init__(self, df, target):

        self.X = df.drop(columns=[target])

        self.y = df[target]

    def compare_models(self):

        X_train,X_test,y_train,y_test = train_test_split(
            self.X,self.y,test_size=0.2
        )

        models = {

            "LinearRegression":LinearRegression(),
            "RandomForest":RandomForestRegressor(),
            "XGBoost":xgb.XGBRegressor()

        }

        results = {}

        for name,model in models.items():

            model.fit(X_train,y_train)

            preds = model.predict(X_test)

            score = r2_score(y_test,preds)

            results[name] = score

        return results