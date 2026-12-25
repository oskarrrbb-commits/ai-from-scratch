#y = 3x + 5
inputs = [1, 2, 3, 4, 5]
targets = [8, 11, 14, 17, 20]

nudge = 0.0001
learning_rate = 0.01

def loss (weight, bias):
    currentLoss = 0
    for x, y in zip(inputs, targets):
        prediction = weight * x + bias
        error = prediction - y 
        currentLoss += error ** 2
    return currentLoss/len(inputs)

weight = 0
bias = 0


for i in range(5000):
    slope_w = (loss(weight + nudge, bias) - loss(weight, bias))/nudge
    slope_b = (loss(weight, bias + nudge) - loss(weight, bias))/nudge
    weight = weight - learning_rate * slope_w
    bias = bias - learning_rate * slope_b
    a = loss(weight, bias)
    if i % 100 == 0:
        print("Weight: ", weight, ": ","Bias: ", bias, "iteration: " ,i)