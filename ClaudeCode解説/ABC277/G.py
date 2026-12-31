import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, K = data[:3].tolist()
MOD = 998244353
edges = data[3:3 + 2 * M].reshape(M, 2) - 1
C = data[3 + 2 * M:]
start = np.concatenate([edges[:, 0], edges[:, 1]])
goal = np.concatenate([edges[:, 1], edges[:, 0]])
order = np.argsort(goal, kind="stable")  # 行き先の順に並べる
start, goal = start[order], goal[order]
degree = np.bincount(goal, minlength=N)
first = np.concatenate([[0], np.cumsum(degree)[:-1]])
inv = np.array([pow(d, MOD - 2, MOD) for d in degree.tolist()], dtype=np.int64)

up = C == 0
state = np.zeros((3, N), dtype=np.int64)  # p, s, q
state[0, 0] = 1
ans = 0
for _ in range(K):
    share = state * inv % MOD
    # 行き先ごとに合計する
    state = np.add.reduceat(share[:, start], first, axis=1) % MOD
    ans += int(state[2, ~up].sum())
    p, s, q = state[:, up]
    state[2, up] = (q + 2 * s + p) % MOD
    state[1, up] = (s + p) % MOD
print(ans % MOD)
