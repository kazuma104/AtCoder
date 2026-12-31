import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, S, T = data[:4]
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(data[4::2], data[5::2]):
        graph[a].append(b)
    INF = 1 << 30
    dist = [INF] * (N + 1)
    dist[S] = 0
    done = [False] * (N + 1)
    queue = deque([S])
    while queue:
        v = queue.popleft()
        if done[v] or not graph[v]:
            continue
        done[v] = True
        d = dist[v]
        first = min(graph[v])
        for u in graph[v]:
            if u == first:
                if d < dist[u]:
                    dist[u] = d
                    queue.appendleft(u)
            elif d + 1 < dist[u]:
                dist[u] = d + 1
                queue.append(u)
    print(dist[T] if dist[T] < INF else -1)


main()
