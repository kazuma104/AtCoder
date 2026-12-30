import sys
import numpy as np

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N = int(data[0])
A = data[1:]
MOD = 998244353

fact = [1] * (2 * N)
for i in range(1, 2 * N):
    fact[i] = fact[i - 1] * i % MOD
inv = np.array([pow(f, MOD - 2, MOD) for f in fact], dtype=np.int64)
fact = np.array(fact, dtype=np.int64)

count = np.bincount(A, minlength=N * N + 1)
ans = 0

# 方法 1：個数が N 以下の数
small = np.nonzero(count[A] <= N)[0]
order = small[np.argsort(A[small], kind="stable")]
value = A[order]
row, col = order // N, order % N
ans += len(order)  # 1 マスだけの道
pair = np.arange(len(order))
for k in range(1, N):
    pair = pair[pair + k < len(order)]
    pair = pair[value[pair] == value[pair + k]]  # k 個後ろも同じ数
    if len(pair) == 0:
        break
    dx = row[pair + k] - row[pair]
    dy = col[pair + k] - col[pair]
    ok = dy >= 0
    dx, dy = dx[ok], dy[ok]
    ways = fact[dx + dy] * inv[dx] % MOD * inv[dy] % MOD
    ans += int(ways.sum())

# 方法 2：個数が N より多い数
large = np.nonzero(count > N)[0]
if len(large):
    grid = A.reshape(N, N)
    dp = np.zeros((len(large), N), dtype=np.int64)
    for i in range(N):
        here = grid[i] == large[:, None]  # この数のマスか
        dp = np.cumsum(dp + here, axis=1) % MOD
        ans += int(dp[here].sum())
print(ans % MOD)
