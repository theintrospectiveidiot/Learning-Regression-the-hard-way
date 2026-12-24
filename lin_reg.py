import random
X = [x for x in range(1, 11)]
Y = [2 * x + 1 for x in X]

L = lambda m, b, n: sum([(y - (m * x) - b) ** 2 for (y, x) in zip(Y, X)]) / n

eps = 1e-9
eta = 0.02
dLdm = lambda m, b, n: (L(m + eps, b, n) - L(m, b, n)) / eps
dLdb = lambda m, b, n: (L(m, b + eps, n) - L(m, b, n)) / eps

def algo(Y: list, X: list):
    m = random.randint(1, 100) 
    b = random.randint(1, 100)
    n = len(X)
    mse = L(m, b, n)
    count = 0
    while mse > 1e-9:
        m -= eta * dLdm(m, b, n)
        b -= eta * dLdb(m, b, n)
        mse = L(m, b, n)
        count += 1
    print(f"Y = {m:.2f} * X + {b:.2f} after {count} iterations")

algo(Y, X)
