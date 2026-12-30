import sys
input = sys.stdin.readline

N, M, P = map(int, input().split())
edges = []
for _ in range(M):
    a, b, c = map(int, input().split())
    edges.append((a, b, c - P))


def reachable(start, pairs):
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


useful = reachable(1, [(a, b) for a, b, c in edges])
useful &= reachable(N, [(b, a) for a, b, c in edges])
edges = [(a, b, c) for a, b, c in edges if a in useful and b in useful]


def solve():
    score = [-10**18] * (N + 1)
    score[1] = 0
    for _ in range(N):
        updated = False
        for a, b, c in edges:
            if score[a] + c > score[b]:
                score[b] = score[a] + c
                updated = True
        if not updated:
            return max(0, score[N])
    return -1  # N 回目にも更新が起きた


print(solve())
