import sys
from bisect import bisect_left, bisect_right
from collections import defaultdict
input = sys.stdin.readline

N, M = map(int, input().split())
vertical = defaultdict(list)  # y 座標 → x の範囲
horizontal = defaultdict(list)  # x 座標 → y の範囲
for _ in range(N):
    a, b, c = map(int, input().split())
    vertical[c].append((a, b))
for _ in range(M):
    d, e, f = map(int, input().split())
    horizontal[d].append((e, f))

xs = sorted(horizontal)
ys = sorted(vertical)
H, W = len(xs) + 1, len(ys) + 1  # 部屋の数


def merge(segments):
    # 重なる線を1本にまとめる
    result = []
    for l, r in sorted(segments):
        if result and l <= result[-1][1]:
            result[-1][1] = max(result[-1][1], r)
        else:
            result.append([l, r])
    return result


# down[i*W+j]：部屋 (i, j) と (i+1, j) の間がふさがっているか
# right[i*W+j]：部屋 (i, j) と (i, j+1) の間がふさがっているか
down = bytearray(H * W)
right = bytearray(H * W)
for i, x in enumerate(xs):
    for l, r in merge(horizontal[x]):
        for j in range(bisect_left(ys, l) + 1, bisect_right(ys, r)):
            down[i * W + j] = 1
for j, y in enumerate(ys):
    for l, r in merge(vertical[y]):
        for i in range(bisect_left(xs, l) + 1, bisect_right(xs, r)):
            right[i * W + j] = 1

start = bisect_left(xs, 0) * W + bisect_left(ys, 0)
seen = bytearray(H * W)
seen[start] = 1
stack = [start]
area = 0
while stack:
    p = stack.pop()
    i, j = divmod(p, W)
    if i == 0 or i == H - 1 or j == 0 or j == W - 1:  # 外側に出た
        area = "INF"
        break
    area += (xs[i] - xs[i - 1]) * (ys[j] - ys[j - 1])
    if not down[p] and not seen[p + W]:
        seen[p + W] = 1
        stack.append(p + W)
    if not down[p - W] and not seen[p - W]:
        seen[p - W] = 1
        stack.append(p - W)
    if not right[p] and not seen[p + 1]:
        seen[p + 1] = 1
        stack.append(p + 1)
    if not right[p - 1] and not seen[p - 1]:
        seen[p - 1] = 1
        stack.append(p - 1)
print(area)
