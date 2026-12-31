N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]


def reachable(start, pairs):
    # start から行ける頂点の集合
    graph = [[] for _ in range(N + 1)]
    for a, b in pairs:
        graph[a].append(b)
    seen = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for u in graph[v]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return seen


from_1 = reachable(1, [(a, b) for a, b, c in edges])
to_N = reachable(N, [(b, a) for a, b, c in edges])  # 逆向きにたどる
useful = from_1 & to_N
edges = [(a, b, c) for a, b, c in edges if a in useful and b in useful]

INF = float("inf")
score = [-INF] * (N + 1)
score[1] = 0
for i in range(N):
    updated = False
    for a, b, c in edges:
        if score[a] + c > score[b]:
            score[b] = score[a] + c
            updated = True
    if not updated:
        break

# N 回目にも更新が起きたなら、いくらでも増やせる
print("inf" if updated else score[N])
