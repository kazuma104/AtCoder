import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    graph = [[] for _ in range(N)]
    cost = [0] * N
    for i in range(2 + N, 2 + N + 2 * M, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
        cost[u] += A[v]
        cost[v] += A[u]
    heap = [(cost[v], v) for v in range(N)]
    heapify(heap)
    done = [False] * N
    ans = 0
    while heap:
        c, v = heappop(heap)
        if done[v] or c != cost[v]:
            continue
        done[v] = True
        ans = max(ans, c)
        for to in graph[v]:
            if not done[to]:
                cost[to] -= A[v]
                heappush(heap, (cost[to], to))
    print(ans)


main()
