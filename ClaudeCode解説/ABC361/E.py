import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
total = 0
for _ in range(N - 1):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))
    graph[b].append((a, c))
    total += c


def farthest(s):
    dist = [-1] * (N + 1)
    dist[s] = 0
    stack = [s]
    while stack:
        v = stack.pop()
        for u, c in graph[v]:
            if dist[u] < 0:
                dist[u] = dist[v] + c
                stack.append(u)
    far = max(dist)
    return dist.index(far), far


a, _ = farthest(1)
_, diameter = farthest(a)
print(2 * total - diameter)
