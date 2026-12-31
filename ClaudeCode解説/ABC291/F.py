import sys
import numpy as np

data = sys.stdin.read().split()
N, M = int(data[0]), int(data[1])
S = data[2:]
INF = 10**9
start = [INF] * (N + M + 1)
start[0] = 0
for i in range(N):
    d = start[i] + 1
    for j, c in enumerate(S[i], 1):
        if c == "1" and d < start[i + j]:
            start[i + j] = d
goal = [INF] * (N + M + 1)
goal[N - 1] = 0
for i in range(N - 2, -1, -1):
    goal[i] = min((goal[i + j] for j, c in enumerate(S[i], 1) if c == "1"), default=INF) + 1

start = np.array(start[:N])
goal = np.array(goal)
can = np.frombuffer("".join(S).encode(), dtype=np.uint8).reshape(N, M) == ord("1")
ans = np.full(N + M + 1, INF)
for length in range(2, M + 1):  # i から i + length への移動
    cost = np.where(can[:, length - 1], start + 1 + goal[length:N + length], INF)
    for d in range(1, length):  # 都市 i + d を飛びこえる
        ans[d:N + d] = np.minimum(ans[d:N + d], cost)
ans[ans >= INF] = -1
print(*ans[1:N - 1].tolist())
