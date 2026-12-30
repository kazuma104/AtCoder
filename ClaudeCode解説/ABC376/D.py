import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)


def solve():
    dist = [-1] * (N + 1)
    dist[1] = 0
    queue = [1]
    for v in queue:
        for u in graph[v]:
            if u == 1:
                return dist[v] + 1
            if dist[u] < 0:
                dist[u] = dist[v] + 1
                queue.append(u)
    return -1


print(solve())
