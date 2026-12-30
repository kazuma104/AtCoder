import numpy as np

N, X = map(int, input().split())
problems = []
for i in range(N):
    s, c, p = map(int, input().split())
    # 問題 i がまだ解けていない集合の番号
    masks = np.array([T for T in range(1 << N) if T >> i & 1])
    problems.append((s, c, p / 100, masks, masks ^ (1 << i)))
f = np.zeros((X + 1, 1 << N))
for x in range(X + 1):
    now = f[x]
    for s, c, p, masks, solved in problems:
        if c <= x:
            before = f[x - c]
            value = p * (s + before[solved]) + (1 - p) * before[masks]
            now[masks] = np.maximum(now[masks], value)
print(f[X, -1])
