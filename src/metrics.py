def mse(y_true, y_pred):
    total_error = 0
    for i in range(len(y_true)):
        total_error += (y_true[i] - y_pred[i]) ** 2
    return total_error / len(y_true)
