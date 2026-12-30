import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A, B, C, D, E, F = data[2:8]
MOD = 998244353
BASE = 10**9


def key(x, y):  # 座標を 1 つの数にする
    return (x + BASE) * (2 * BASE + 1) + (y + BASE)


walls = np.sort(key(data[8::2], data[9::2]))
walls = np.append(walls, 9 * 10**18)  # 番兵

dp = np.zeros((N + 2, N + 2), dtype=np.int64)  # 0 番は余分（前がないとき用）
dp[1, 1] = 1
for n in range(1, N + 1):
    i = np.arange(n + 1)[:, None]
    j = np.arange(n + 1)[None, :]
    k = n - i - j
    now = dp[1:n + 2, 1:n + 2] + dp[:n + 1, 1:n + 2] + dp[1:n + 2, :n + 1]
    x = i * A + j * C + k * E
    y = i * B + j * D + k * F
    near = (np.abs(x) <= BASE) & (np.abs(y) <= BASE) & (k >= 0)
    code = key(x[near], y[near])
    hit = walls[np.searchsorted(walls, code)] == code
    values = now[near]
    values[hit] = 0
    now[near] = values
    now[np.broadcast_to(k < 0, now.shape)] = 0
    dp[1:n + 2, 1:n + 2] = now % MOD
print(int(dp.sum() % MOD))
