import sys


def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    # かたまりに番号を付ける
    across = [[-1] * W for _ in range(H)]
    down = [[-1] * W for _ in range(H)]
    n = m = 0
    for i in range(H):
        for j in range(W):
            if S[i][j] == "#":
                continue
            if j > 0 and S[i][j - 1] == ".":
                across[i][j] = across[i][j - 1]
            else:
                across[i][j] = n
                n += 1
            if i > 0 and S[i - 1][j] == ".":
                down[i][j] = down[i - 1][j]
            else:
                down[i][j] = m
                m += 1
    graph = [[] for _ in range(n)]
    for i in range(H):
        for j in range(W):
            if across[i][j] >= 0:
                graph[across[i][j]].append(down[i][j])

    # 最大マッチング（ホップクロフト・カープ法）
    left = [-1] * n
    right = [-1] * m
    count = 0
    while True:
        level = [-1] * n
        queue = [v for v in range(n) if left[v] < 0]
        for v in queue:
            level[v] = 0
        found = False
        for v in queue:
            for to in graph[v]:
                u = right[to]
                if u < 0:
                    found = True
                elif level[u] < 0:
                    level[u] = level[v] + 1
                    queue.append(u)
        if not found:
            break
        pointer = [0] * n
        for s in range(n):
            if left[s] >= 0:
                continue
            path = [s]
            while path:
                v = path[-1]
                if pointer[v] == len(graph[v]):
                    path.pop()
                    if path:
                        pointer[path[-1]] += 1
                    continue
                to = graph[v][pointer[v]]
                u = right[to]
                if u < 0:  # 空いている相手が見つかった
                    for x in path:
                        y = graph[x][pointer[x]]
                        left[x] = y
                        right[y] = x
                    count += 1
                    break
                if level[u] == level[v] + 1:
                    path.append(u)
                else:
                    pointer[v] += 1
    print(count)


main()
