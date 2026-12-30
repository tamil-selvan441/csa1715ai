# 16. Feed Forward Neural Network trained with backpropagation (XOR problem)
import math
import random

random.seed(1)
INPUTS, HIDDEN, RATE, EPOCHS = 2, 4, 0.5, 10000


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


# The last weight of every neuron is its bias
hidden_w = [[random.uniform(-1, 1) for _ in range(INPUTS + 1)]
            for _ in range(HIDDEN)]
output_w = [random.uniform(-1, 1) for _ in range(HIDDEN + 1)]


def forward(x):
    hidden = [sigmoid(sum(w * v for w, v in zip(ws, x + [1])))
              for ws in hidden_w]
    output = sigmoid(sum(w * v for w, v in zip(output_w, hidden + [1])))
    return hidden, output


data = [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 0)]

for epoch in range(EPOCHS + 1):
    loss = 0
    for x, target in data:
        hidden, output = forward(x)
        loss += (target - output) ** 2
        d_out = (target - output) * output * (1 - output)
        d_hid = [d_out * output_w[j] * hidden[j] * (1 - hidden[j])
                 for j in range(HIDDEN)]
        for j, v in enumerate(hidden + [1]):
            output_w[j] += RATE * d_out * v
        for j in range(HIDDEN):
            for i, v in enumerate(x + [1]):
                hidden_w[j][i] += RATE * d_hid[j] * v
    if epoch % 2000 == 0:
        print(f"Epoch {epoch:5d}  Loss {loss / len(data):.5f}")

print("\nInput    Target  Output  Predicted")
for x, target in data:
    _, output = forward(x)
    print(f"{x}   {target}       {output:.3f}   {round(output)}")
