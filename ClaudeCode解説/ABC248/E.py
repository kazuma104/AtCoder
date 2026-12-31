from math import gcd

N, K = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(N)]
if K == 1:
    print("Infinity")
else:
    found = [0] * (N + 1)  # found[m] = m 個の点を通る直線が見つかった回数
    for i in range(N):
        x, y = points[i]
        count = {}
        for j in range(N):
            if j != i:
                dx, dy = points[j][0] - x, points[j][1] - y
                g = gcd(dx, dy)
                if dx < 0 or (dx == 0 and dy < 0):
                    g = -g  # 向きをそろえる
                direction = (dx // g, dy // g)
                count[direction] = count.get(direction, 0) + 1
        for c in count.values():
            found[c + 1] += 1
    print(sum(found[m] // m for m in range(K, N + 1)))
