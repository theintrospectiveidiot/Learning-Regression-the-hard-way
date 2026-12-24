import random
X = [random.randrange(1, 10000) for x in range(0, 10000)]
Y = [2 * x + 1 for x in X]

# standardizing
n = len(X)
mu = sum(X) / n
sd = (sum((x - mu) ** 2 for x in X) / n) ** 0.5
Z = [(x - mu) / sd for x in X]

L = lambda m, b, n: sum((y - (m * x) - b) ** 2 for (y, x) in zip(Y, Z)) / n

eps = 1e-6
eta = 0.1
dLdm = lambda m, b, n: (L(m + eps, b, n) - L(m, b, n)) / eps
dLdb = lambda m, b, n: (L(m, b + eps, n) - L(m, b, n)) / eps

def algo():
    m = random.randint(1, 100) 
    b = random.randint(1, 100)
    mse = L(m, b, n)
    count = 0
    while mse > 1e-9:
        if count and count % 100 == 0:
            print(f"at iteration {count}: [m: {m / sd:.3f} | b: {b - m * mu / sd:.3f} | mse: {mse}]")
        m -= eta * dLdm(m, b, n)
        b -= eta * dLdb(m, b, n)
        mse = L(m, b, n)
        count += 1
    print(f"Y = {m / sd:.2f} * X + {b - m * mu / sd:.2f} after {count} iterations")

algo()
