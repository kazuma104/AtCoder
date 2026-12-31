N, M = map(int, input().split())
rows = [0] * N
for _ in range(M):
    u, v = map(int, input().split())
    rows[u - 1] |= 1 << v - 1
    rows[v - 1] |= 1 << u - 1
# 掃き出し法
pivots = []  # (列, 行)
for c in range(N):
    k = len(pivots)
    for i in range(k, N):
        if rows[i] >> c & 1:
            rows[k], rows[i] = rows[i], rows[k]
            for j in range(N):
                if j != k and rows[j] >> c & 1:
                    rows[j] ^= rows[k]
            pivots.append(c)
            break
free = [c for c in range(N) if c not in pivots]
X = [0] * N
for bit, f in enumerate(free):  # f だけを 1 にした答え
    X[f] |= 1 << bit
    for i, c in enumerate(pivots):
        if rows[i] >> f & 1:
            X[c] |= 1 << bit
if 0 in X:
    print("No")
else:
    print("Yes")
    print(*X)
