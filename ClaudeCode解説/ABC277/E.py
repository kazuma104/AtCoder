import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    # 頂点 v の、偶数回の状態を v、奇数回の状態を v + N とする
    graph = [[] for _ in range(2 * N)]
    for i in range(M):
        u, v, a = data[3 + 3 * i:6 + 3 * i]
        shift = 0 if a else N
        graph[u - 1 + shift].append(v - 1 + shift)
        graph[v - 1 + shift].append(u - 1 + shift)
    switch = [False] * N
    for s in data[3 + 3 * M:]:
        switch[s - 1] = True

    INF = 10**9
    dist = [INF] * (2 * N)
    dist[0] = 0
    queue = deque([0])
    while queue:
        v = queue.popleft()
        d = dist[v]
        if switch[v % N]:
            u = (v + N) % (2 * N)
            if dist[u] > d:
                dist[u] = d
                queue.appendleft(u)
        for u in graph[v]:
            if dist[u] > d + 1:
                dist[u] = d + 1
                queue.append(u)
    ans = min(dist[N - 1], dist[2 * N - 1])
    print(ans if ans < INF else -1)


main()
