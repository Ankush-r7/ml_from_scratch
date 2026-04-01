from src.linear_regression import predict
from src.metrics import mse

X = [[1], [2], [3]]
y = [2, 4, 6]

w = [1]
b = 0

preds = predict(X, w, b)
print("Predictions:", preds)

error = mse(y, preds)
print("MSE:",error)
