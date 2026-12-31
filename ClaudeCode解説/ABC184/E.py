import sys


def main():
    H, W = map(int, sys.stdin.readline().split())
    WIDTH = W + 1
    # 周りに壁を付けて1列にする
    grid = "#" * WIDTH + "".join(sys.stdin.readline().strip() + "#" for _ in range(H)) + "#" * WIDTH
    places = {}
    for i, c in enumerate(grid):
        if "a" <= c <= "z":
            places.setdefault(c, []).append(i)

    start, goal = grid.index("S"), grid.index("G")
    dist = [-1] * len(grid)
    dist[start] = 0
    queue = [start]
    for v in queue:
        d = dist[v] + 1
        for to in (v - 1, v + 1, v - WIDTH, v + WIDTH):
            if dist[to] < 0 and grid[to] != "#":
                dist[to] = d
                queue.append(to)
        if grid[v] in places:
            for to in places.pop(grid[v]):  # 1回使ったら消す
                if dist[to] < 0:
                    dist[to] = d
                    queue.append(to)
    print(dist[goal])


main()
