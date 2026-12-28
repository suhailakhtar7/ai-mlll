# Practical 28: Bias-Variance tradeoff using k-NN with different k
import random

random.seed(1)

def make(n):
    data = []
    for _ in range(n):
        x, y = random.random(), random.random()
        label = int(x + y > 1)
        if random.random() < 0.15:      # noise
            label = 1 - label
        data.append(((x, y), label))
    return data

train, test = make(100), make(300)

def knn(p, k):
    near = sorted(train, key=lambda d: (d[0][0]-p[0])**2 + (d[0][1]-p[1])**2)[:k]
    return int(sum(label for _, label in near) * 2 > k)

def accuracy(data, k):
    return sum(knn(p, k) == label for p, label in data) / len(data)

print(f"{'k':>4} {'train':>7} {'test':>7}")
for k in [1, 3, 7, 15, 31, 61, 99]:
    print(f"{k:>4} {accuracy(train, k):>7.2f} {accuracy(test, k):>7.2f}")
print("\nSmall k: high variance (overfit). Very large k: high bias (underfit).")
