import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

data=pd.read_csv("passenger_traffic.csv")

model=ARIMA(data["passenger_count"],order=(2,1,2))
fit=model.fit()

forecast=fit.forecast(steps=30)

print(forecast)