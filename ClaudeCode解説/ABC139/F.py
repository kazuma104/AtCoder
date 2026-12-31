from math import atan2, sqrt

N = int(input())
engines = [tuple(map(int, input().split())) for _ in range(N)]
engines.sort(key=lambda e: atan2(e[1], e[0]))  # 角度の順

best = 0  # 距離の2乗
for start in range(N):
    X = Y = 0
    for k in range(N):
        x, y = engines[(start + k) % N]
        X += x
        Y += y
        best = max(best, X * X + Y * Y)
print(sqrt(best))
