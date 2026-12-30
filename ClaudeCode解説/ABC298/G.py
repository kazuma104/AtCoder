import numpy as np

H, W, T = map(int, input().split())
s = [list(map(int, input().split())) for _ in range(H)]
S = [[0] * (W + 1) for _ in range(H + 1)]
for i in range(H):
    for j in range(W):
        S[i + 1][j + 1] = S[i][j + 1] + S[i + 1][j] - S[i][j] + s[i][j]

rectangles = []  # 小さい長方形から順に
for h in range(1, H + 1):
    for w in range(1, W + 1):
        for a in range(H - h + 1):
            for c in range(W - w + 1):
                rectangles.append((a, a + h, c, c + w))
total = {(a, b, c, d): S[b][d] - S[a][d] - S[b][c] + S[a][c] for a, b, c, d in rectangles}
m = np.array(sorted(set(total.values())), dtype=np.int64)  # 最小値の候補
INF = 4 * 10**18

dp = {}
for a, b, c, d in rectangles:
    x = total[a, b, c, d]
    size = min((b - a) * (d - c), T + 1)  # 切る回数は size - 1 まで
    best = np.full((size, len(m)), INF, dtype=np.int64)
    best[0] = np.where(x >= m, x, INF)
    pairs = [((a, k, c, d), (k, b, c, d)) for k in range(a + 1, b)]
    pairs += [((a, b, c, k), (a, b, k, d)) for k in range(c + 1, d)]
    for p, q in pairs:
        P, Q = dp[p], dp[q]
        for t1 in range(len(P)):
            n = min(len(Q), size - 1 - t1)
            if n > 0:
                part = best[t1 + 1:t1 + 1 + n]
                np.minimum(part, np.maximum(P[t1], Q[:n]), out=part)
    dp[a, b, c, d] = best
print(int((dp[0, H, 0, W][T] - m).min()))
