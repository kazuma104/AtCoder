import sys
from bisect import bisect_left
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    B = data[2 + N:]
    order = sorted(range(N), key=lambda i: B[i])  # B の順に並べた頂点
    values = [B[i] for i in order]

    INF = 10**18
    dist = [INF] * N  # 輪の k 番目に着くための最短距離
    heap = []

    def leave(v, d):
        # 頂点 v から距離 d で出発する
        k = bisect_left(values, M - A[v])
        if k == N:
            k = 0
        d += (A[v] + values[k]) % M
        if d < dist[k]:
            dist[k] = d
            heappush(heap, (d, k))

    leave(0, 0)
    while heap:
        d, k = heappop(heap)
        if d > dist[k]:
            continue
        v = order[k]
        if v == N - 1:
            print(d)
            return
        leave(v, d)
        # 輪の次の頂点へ歩く
        n = k + 1
        if n < N:
            d += values[n] - values[k]
        else:
            n = 0
            d += values[0] + M - values[k]
        if d < dist[n]:
            dist[n] = d
            heappush(heap, (d, n))


main()
