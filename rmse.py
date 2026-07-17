# calculate the root mean square error (RMSE) between the true values and predicted values. 
# The function takes two arguments: y_true (the true values) and y_pred (the predicted values). 
# It computes the mean squared error, takes the square root of that value, and returns the result rounded to three decimal places.
import numpy as np

def rmse(y_true, y_pred):
	rmse_res=np.mean((y_pred-y_true)**2)
	rmse_res=np.sqrt(rmse_res)
	return round(rmse_res,3)

