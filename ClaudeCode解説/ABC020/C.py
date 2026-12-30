import heapq

H, W, T = map(int, input().split())
grid = [input() for _ in range(H)]
for i in range(H):
    for j in range(W):
        if grid[i][j] == "S":
            start = (i, j)
        if grid[i][j] == "G":
            goal = (i, j)


def shortest(x):
    # 黒マスに x 秒かかるときの、S から G への最短時間
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, (i, j) = heapq.heappop(heap)
        if (i, j) == goal:
            return d
        if d > dist[(i, j)]:
            continue
        for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= ni < H and 0 <= nj < W:
                nd = d + (x if grid[ni][nj] == "#" else 1)
                if nd < dist.get((ni, nj), float("inf")):
                    dist[(ni, nj)] = nd
                    heapq.heappush(heap, (nd, (ni, nj)))


ok, ng = 1, T
while ng - ok > 1:
    mid = (ok + ng) // 2
    if shortest(mid) <= T:
        ok = mid
    else:
        ng = mid
print(ok)
