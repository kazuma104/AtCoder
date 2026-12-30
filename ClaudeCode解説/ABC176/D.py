import sys
from collections import deque
input = sys.stdin.readline


def main():
    H, W = map(int, input().split())
    ch, cw = map(int, input().split())
    dh, dw = map(int, input().split())

    # 周囲を2マスの壁で囲み、1次元配列にする(範囲外チェックが不要になる)
    width = W + 4
    grid = "#" * (width * 2)
    for _ in range(H):
        grid += "##" + input().strip() + "##"
    grid += "#" * (width * 2)

    start = (ch + 1) * width + (cw + 1)
    goal = (dh + 1) * width + (dw + 1)

    walk = (1, -1, width, -width)
    warp = [dy * width + dx for dy in range(-2, 3) for dx in range(-2, 3)
            if abs(dy) + abs(dx) >= 2]

    INF = 10**9
    dist = [INF] * len(grid)
    dist[start] = 0
    done = [False] * len(grid)
    queue = deque([start])

    while queue:
        v = queue.popleft()
        if done[v]:
            continue
        done[v] = True
        d = dist[v]
        for move in walk:  # コスト0 → 先頭に入れる
            u = v + move
            if grid[u] == "." and d < dist[u]:
                dist[u] = d
                queue.appendleft(u)
        for move in warp:  # コスト1 → 末尾に入れる
            u = v + move
            if grid[u] == "." and d + 1 < dist[u]:
                dist[u] = d + 1
                queue.append(u)

    print(dist[goal] if dist[goal] < INF else -1)


if __name__ == "__main__":
    main()
