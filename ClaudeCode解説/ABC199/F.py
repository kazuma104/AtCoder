import numpy as np

MOD = 10**9 + 7


def multiply(X, Y):
    # X を上と下に分けて、あふれないように掛ける
    high, low = X >> 15, X & 32767
    return ((high @ Y % MOD << 15) + low @ Y) % MOD


N, M, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64).reshape(-1, 1)
half = pow(2 * M, MOD - 2, MOD)  # 1 / (2M)
T = np.eye(N, dtype=np.int64)
for _ in range(M):
    x, y = map(int, input().split())
    x -= 1
    y -= 1
    T[x, y] += half
    T[y, x] += half
    T[x, x] -= half
    T[y, y] -= half
T %= MOD

while K > 0:
    if K % 2 == 1:
        A = multiply(T, A)
    T = multiply(T, T)
    K //= 2
for a in A.flatten().tolist():
    print(a % MOD)
