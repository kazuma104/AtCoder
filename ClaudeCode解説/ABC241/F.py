import sys
from bisect import bisect_left
input = sys.stdin.readline

H, W, N = map(int, input().split())
sx, sy = map(int, input().split())
gx, gy = map(int, input().split())
row = {}  # 行ごとの障害物の列番号
col = {}  # 列ごとの障害物の行番号
for _ in range(N):
    x, y = map(int, input().split())
    row.setdefault(x, []).append(y)
    col.setdefault(y, []).append(x)
for blocks in list(row.values()) + list(col.values()):
    blocks.sort()

dist = {(sx, sy): 0}
queue = [(sx, sy)]
for x, y in queue:
    nexts = []
    blocks = row.get(x, [])
    i = bisect_left(blocks, y)
    if i > 0:  # 左に障害物がある
        nexts.append((x, blocks[i - 1] + 1))
    if i < len(blocks):
        nexts.append((x, blocks[i] - 1))
    blocks = col.get(y, [])
    i = bisect_left(blocks, x)
    if i > 0:
        nexts.append((blocks[i - 1] + 1, y))
    if i < len(blocks):
        nexts.append((blocks[i] - 1, y))
    for p in nexts:
        if p not in dist:
            dist[p] = dist[x, y] + 1
            queue.append(p)
print(dist.get((gx, gy), -1))
