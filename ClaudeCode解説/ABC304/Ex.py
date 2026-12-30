import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    indegree = [0] * (N + 1)
    for i in range(2, 2 + 2 * M, 2):
        s, t = data[i], data[i + 1]
        graph[s].append(t)
        indegree[t] += 1
    pos = 2 + 2 * M
    L = [0] + data[pos::2]
    R = [0] + data[pos + 1::2]
    order = [v for v in range(1, N + 1) if indegree[v] == 0]
    for v in order:
        for u in graph[v]:
            if L[u] < L[v] + 1:
                L[u] = L[v] + 1
            indegree[u] -= 1
            if indegree[u] == 0:
                order.append(u)
    if len(order) < N:
        print("No")
        return
    for v in reversed(order):
        for u in graph[v]:
            if R[v] > R[u] - 1:
                R[v] = R[u] - 1
    waiting = [[] for _ in range(N + 1)]
    for v in range(1, N + 1):
        if L[v] > N:
            print("No")
            return
        waiting[L[v]].append(v)
    P = [0] * (N + 1)
    heap = []
    for i in range(1, N + 1):
        for v in waiting[i]:
            heappush(heap, (R[v], v))
        if not heap:
            print("No")
            return
        r, v = heappop(heap)
        if r < i:
            print("No")
            return
        P[v] = i
    print("Yes")
    print(*P[1:])


main()
