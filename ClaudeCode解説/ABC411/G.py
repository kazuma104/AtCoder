import sys
import numpy as np

MOD = 998244353
data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
c = np.bincount((data[2::2] - 1) * N + data[3::2] - 1, minlength=N * N).reshape(N, N)
c = c + c.T
sets = np.arange(1 << N)
number = np.zeros(1 << N, dtype=np.int8)  # 頂点の個数
top = np.zeros(1 << N, dtype=np.int8)  # 一番大きい頂点
for v in range(N):
    number[1 << v:2 << v] = number[:1 << v] + 1
    top[1 << v:2 << v] = v
dp = np.zeros((1 << N, N), dtype=np.int64)
for v in range(N):
    dp[1 << v, v] = 1
twice = 0  # 3 頂点以上のサイクルの 2 倍
for k in range(1, N + 1):
    S = np.flatnonzero(number == k)
    step = dp[S] @ c % MOD  # step[S][v] = S から v へ進む道の個数
    if k >= 3:
        twice += int(step[np.arange(len(S)), top[S]].sum())
    if k < N:
        t = top[S]
        for v in range(N - 1):
            ok = np.flatnonzero((S >> v & 1 == 0) & (t > v))
            dp[S[ok] | 1 << v, v] = step[ok, v]
two = sum(int(x) * (int(x) - 1) // 2 for x in c[np.triu_indices(N)])
print((twice * (MOD + 1) // 2 + two) % MOD)
