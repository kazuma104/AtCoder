import numpy as np

N = int(input())
S = input() * 2
MOD = 998244353
SIZE = 2 * N
right = np.array([1 if c == "R" else 0 for c in S], dtype=np.int64)
left = 1 - right
inv = [0, 1] + [pow(i, MOD - 2, MOD) for i in range(2, N + 1)]

# W[d][l] = 区間 (l, l+d) の除き方の数 ÷ (間の人数)!
W = [None] * (N + 1)
C = [None] * (N + 1)
W[1] = np.ones(SIZE, dtype=np.int64)
C[1] = np.zeros(SIZE, dtype=np.int64)
for d in range(2, N + 1):
    n = SIZE - d
    a = right[:n]  # 左の人が右を向いている
    b = left[d:]  # 右の人が左を向いている
    ways = np.zeros(n, dtype=np.int64)
    weighted = np.zeros(n, dtype=np.int64)  # (k - l) を掛けた合計
    cost = np.zeros(n, dtype=np.int64)
    for x in range(1, d):  # k = l + x
        w1, w2 = W[x][:n], W[d - x][x:x + n]
        w = w1 * w2 % MOD
        ways += w
        weighted += w * x
        cost += (C[x][:n] * w2 + w1 * C[d - x][x:x + n]) % MOD
    ways %= MOD
    weighted %= MOD
    # 最後に k を除くコスト：左の人なら k-l、右の人なら r-k
    last = a * weighted + b * (ways * d - weighted)
    W[d] = (a + b) * ways % MOD * inv[d - 1] % MOD
    C[d] = ((a + b) * (cost % MOD) + last) % MOD * inv[d - 1] % MOD
print(int(C[N][:N].sum() % MOD) * inv[N] % MOD)
