X, K, D = map(int, input().split())
X = abs(X)
steps = min(K, X // D)
X -= steps * D
if (K - steps) % 2 == 1:
    X = abs(X - D)
print(X)
