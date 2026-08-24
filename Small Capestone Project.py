import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error
import numpy as np

data=pd.read_csv("hours_score.csv")

X=data[['Hours']]#Double Bracket=20 input
Y=data['Score']#Target Column

model=LinearRegression()
model.fit(X,Y)

predicted_score=model.predict(X)

#evaluate
mae=mean_absolute_error(Y,predicted_score)
mse=mean_squared_error(Y,predicted_score)
rmse=np.sqrt(mse)

#Show Result
print("Mean Absolute Error(MAE): ",mae)
print("Mean Squared Error(MSE): ",mse)
print("Root Mean Squared Error(RMSE): ",rmse)


new_prediction=model.predict([[7]])
print(f"Predicted Score for 7 hours: ",new_prediction)