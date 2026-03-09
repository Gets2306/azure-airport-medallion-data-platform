import xgboost as xgb
import pandas as pd
from sklearn.model_selection import train_test_split

data=pd.read_csv("retail_sales.csv")

X=data.drop("sales",axis=1)
y=data["sales"]

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2)

model=xgb.XGBRegressor()

model.fit(X_train,y_train)

pred=model.predict(X_test)

print(pred)