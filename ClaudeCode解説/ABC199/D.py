N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a - 1].append(b - 1)
    graph[b - 1].append(a - 1)

color = [0] * N  # 0 はまだ塗っていない


def paint(order, i):
    if i == len(order):
        return 1
    v = order[i]
    used = {color[to] for to in graph[v]}
    ways = 0
    for c in (1, 2, 3):
        if c not in used:
            color[v] = c
            ways += paint(order, i + 1)
    color[v] = 0
    return ways


seen = [False] * N
ans = 1
for start in range(N):
    if seen[start]:
        continue
    order = [start]  # つながっている順
    seen[start] = True
    for v in order:
        for to in graph[v]:
            if not seen[to]:
                seen[to] = True
                order.append(to)
    color[start] = 1  # 最初は赤に決めて、3倍する
    ans *= 3 * paint(order, 1)
print(ans)
