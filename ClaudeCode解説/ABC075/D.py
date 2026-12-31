N, K = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(N)]
xs = sorted(x for x, y in points)

best = float("inf")
for i in range(N):
    for j in range(i + 1, N):
        left, right = xs[i], xs[j]
        # 左右の間にある点を、y の順に並べる
        ys = sorted(y for x, y in points if left <= x <= right)
        for k in range(len(ys) - K + 1):
            height = ys[k + K - 1] - ys[k]
            best = min(best, (right - left) * height)
print(best)
