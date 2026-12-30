import sys
from heapq import heappush, heappop
input = sys.stdin.readline


def main():
    N = int(input())
    go = [()]
    for i in range(1, N):
        a, b, x = map(int, input().split())
        go.append(((i + 1, a), (x, b)))
    INF = 10**18
    dist = [INF] * (N + 1)
    dist[1] = 0
    heap = [(0, 1)]
    while heap:
        d, v = heappop(heap)
        if v == N:
            break
        if d > dist[v]:
            continue
        for u, c in go[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                heappush(heap, (d + c, u))
    print(dist[N])


main()
