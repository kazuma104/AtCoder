import sys
from collections import deque
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)


def distances(start):
    dist = [-1] * (N + 1)
    dist[start] = 0
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + 1
                queue.append(u)
    return dist


black = distances(1)
white = distances(N)
first = sum(1 for v in range(1, N + 1) if black[v] <= white[v])
print("Fennec" if first > N - first else "Snuke")
