import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
W = data[2:2 + N]
U, V = data[2 + N::2] - 1, data[3 + N::2] - 1
ok = U != V
U, V = U[ok], V[ok]
start, goal = np.concatenate((U, V)), np.concatenate((V, U))
order = np.argsort(goal, kind="stable")  # 行き先ごとにまとめる
start, goal = start[order], goal[order]
INF = 1 << 60
if N == 1:
    print(0)
else:
    first = np.flatnonzero(np.concatenate(([True], goal[1:] != goal[:-1])))
    dp = np.full(N, INF, dtype=np.int64)
    dp[0] = W[0] * (N - 1)
    for k in range(N - 2, -1, -1):
        dp = np.minimum.reduceat(dp[start], first) + W * k
        dp[0] = min(int(dp[0]), int(W[0]) * k)
        dp = np.minimum(dp, INF)
    print("\n".join(map(str, dp.tolist())))
