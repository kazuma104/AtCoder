X, K = map(int, input().split())
for i in range(1, K + 1):
    p = 10 ** i
    X = (X + p // 2) // p * p
print(X)
