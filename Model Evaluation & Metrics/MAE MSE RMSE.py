from sklearn.metrics import mean_absolute_error,mean_squared_error
import numpy as np

#real Score
real_scores=[90,60,80,100]

#model guess
predicted_scores=[85,70,70,95]

mae=mean_absolute_error(real_scores,predicted_scores)
mse=mean_squared_error(real_scores,predicted_scores)
rmse=np.sqrt(mse)#(sqrt function finds the square root of the desired value)

print("MAE:On average off by: ",mae)
print("MSE:Squared Mistake Value: ",mse)
print("RMSE:Final Relastic error: ",rmse)