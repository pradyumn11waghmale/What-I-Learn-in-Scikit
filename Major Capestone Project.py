import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import numpy as np
import matplotlib.pyplot as plt

data=pd.read_csv("student_dataset_8000.csv")

x=data[['Study_Hours']]
y=data['Final_Score']

#train model
model=LinearRegression()
model.fit(x,y)
predicted_score=model.predict(x)

#valid Regression Metrices
mae=mean_absolute_error(y,predicted_score)
mse=mean_squared_error(y,predicted_score)
rmse=np.sqrt(mse)
r2=r2_score(y,predicted_score)

#show Result
print("Mean Absolute Error(MAE): ",round(mae,2))
print("Mean Squared Error(MSE): ",round(mse,2))
print("Root Mean Squared Root(RMSE): ",round(rmse,2))
print("R^2 Score (Model Accuracy): ",round(r2,4))#if it is closer to one it is better output

#Visual Representation(Histogram)
plt.figure(figsize=(10,6))
plt.hist(data["Final_Score"],bins=30,color="skyblue",edgecolor='black')
plt.title("Distribution ofFINAL EXAM SCORE")
plt.xlabel("Final Exam Score")
plt.ylabel("Number of Students")
plt.grid(True)
plt.show()

#Scatterd Plot 
plt.figure(figsize=(10,6))
plt.scatter(x,y,color="skyblue",label='Actual Score')
plt.plot(x,predicted_score,color='red',label="Predicted Scores (Regression Line)")
plt.title("Model Prediction VS  Actual Score ")
plt.xlabel("Study Hours")
plt.ylabel("Final Output")
plt.grid(True)
plt.show()

new_hours=9
predicted_new_score=model.predict([[new_hours]])
print(f"Predicted Final Score for{new_hours}Hours is {predicted_new_score}Score")