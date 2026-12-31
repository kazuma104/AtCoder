def main():
    H, W = map(int, input().split())
    w = W + 1
    grid = "".join(input() + "#" for _ in range(H)) + "#" * w
    size = len(grid)
    # 場所の番号 = マス + 偶奇 * size
    can = [c not in "#x" for c in grid] + [c not in "#o" for c in grid]
    start, goal = grid.index("S"), grid.index("G")
    dist = [-1] * (2 * size)
    dist[start] = 0
    queue = [start]
    for s in queue:
        p = s // size * size
        v = s - p
        if v == goal:
            print(dist[s])
            return
        for u in (v - 1, v + 1, v - w, v + w):
            if can[u + p] if u >= 0 else False:
                t = u + (size - p if grid[u] == "?" else p)
                if dist[t] < 0:
                    dist[t] = dist[s] + 1
                    queue.append(t)
    print(-1)


main()
