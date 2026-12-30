import sys
input = sys.stdin.readline

INF = float("inf")
SPEED = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}

# high[軸][速さ] = 最大の座標、low[軸][速さ] = 最小の座標
high = [{1: -INF, 0: -INF, -1: -INF} for _ in range(2)]
low = [{1: INF, 0: INF, -1: INF} for _ in range(2)]
for _ in range(int(input())):
    x, y, d = input().split()
    for axis, value in enumerate((int(x), int(y))):
        v = SPEED[d][axis]
        high[axis][v] = max(high[axis][v], value)
        low[axis][v] = min(low[axis][v], value)

times = {0.0}
for lines in high + low:
    for v1, v2 in ((1, 0), (1, -1), (0, -1)):
        a, b = lines[v1], lines[v2]
        if abs(a) != INF and abs(b) != INF:
            t = (b - a) / (v1 - v2)  # 2本の直線の交点
            if t > 0:
                times.add(t)


def area(t):
    result = 1
    for axis in range(2):
        top = max(value + v * t for v, value in high[axis].items())
        bottom = min(value + v * t for v, value in low[axis].items())
        result *= top - bottom
    return result


print(area(min(times, key=area)))
