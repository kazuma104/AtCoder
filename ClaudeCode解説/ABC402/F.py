import numpy as np

N, M = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(N)]
# front[i] = 行 i のマスまで来たときの、余りの一覧
front = [np.array([A[0][0] % M], dtype=np.int64)]
for d in range(1, N):
    new = []
    for i in range(d + 1):
        parts = []
        if i > 0:
            parts.append(front[i - 1])
        if i < d:
            parts.append(front[i])
        new.append((np.concatenate(parts) * 10 + A[i][d - i]) % M)
    front = new
# back[i] = 行 i のマスから右下までの、余りの一覧（自分の数字を含む）
back = {N - 1: np.array([A[N - 1][N - 1] % M], dtype=np.int64)}
power = 1
for d in range(2 * N - 3, N - 1, -1):
    power = power * 10 % M
    new = {}
    for i in range(d - N + 1, N):
        parts = [back[k] for k in (i, i + 1) if k in back]
        new[i] = (np.concatenate(parts) + A[i][d - i] * power) % M
    back = new
best = 0
power = pow(10, N - 1, M)
for i in range(N):
    p = front[i] * power % M
    if N == 1:
        q = np.zeros(1, dtype=np.int64)
    else:
        q = np.concatenate([back[k] for k in (i, i + 1) if k in back])
    q.sort()
    k = np.searchsorted(q, M - p) - 1  # p + q < M となる最大の q
    best = max(best, int(((p + q[k]) % M).max()))  # k = -1 なら、一番大きい q になる
    best = max(best, int(((p + q[-1]) % M).max()))
print(best)
