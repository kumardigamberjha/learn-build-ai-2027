# Writing my first recap machine learning code where it learns from the error 

n = 3
target = 2970
# weight = 900
weight = 1050

epoch = 200

def calculate_prediction(n, target, w):
    for i in range(epoch):
        prediction = n * w
        print("prediction: ", prediction)
        error = target - prediction
        print("Error: ", error)
        if prediction == target:
            return w

        if error < 0:
            # prediction is high, decrease the weight
            w = w - 1

        else:
            # prediction is less, increase the weight
            w += 1

        print("W: ", w)

    return w


x = calculate_prediction(n, target, weight)
print("X: ", x)


def find_value(n, w):
    prediction = n * w
    return prediction

new = 5
y = find_value(new, x)
print(f"Prediction of {new}: ", y)