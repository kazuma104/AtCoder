from math import atan2, pi

N = int(input())
P = sorted(tuple(map(int, input().split()))[::-1] for _ in range(N))
P = [(x, y) for y, x in P]  # 下にある順
MOD = 10**9 + 7


def area2(a, b, c):
    # 三角形の面積の2倍（反時計回りならプラス）
    ax, ay = P[a]
    bx, by = P[b]
    cx, cy = P[c]
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


left = [[0] * N for _ in range(N)]  # 直線 a → b の左側の点の集合
edges = []
for a in range(N):
    for b in range(N):
        if a == b:
            continue
        for c in range(N):
            if area2(a, b, c) > 0:
                left[a][b] |= 1 << c
        angle = atan2(P[b][1] - P[a][1], P[b][0] - P[a][0])
        if angle < 0:
            angle += 2 * pi
        edges.append((angle, a, b))
edges.sort()

ans = 0
for p in range(N):  # 一番下の頂点
    dp = [[0, 0] for _ in range(N)]
    for _, a, b in edges:
        if a < p or b < p:
            continue
        if a == p:  # 最初の辺
            dp[b][0] += 1
        elif b == p:  # 最後の辺
            ans += dp[a][0]
        elif left[p][a] >> b & 1:
            inside = left[p][a] & left[a][b] & left[b][p]
            weight = pow(2, bin(inside).count("1"), MOD)
            odd = area2(p, a, b) % 2
            dp[b][odd] += dp[a][0] * weight % MOD
            dp[b][1 - odd] += dp[a][1] * weight % MOD
print((ans - N * (N - 1) // 2) % MOD)
