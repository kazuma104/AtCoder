import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N)]
    for i in range(3, 3 + 3 * M, 3):
        a, b, c = data[i] - 1, data[i + 1] - 1, data[i + 2]
        graph[a].append((b, c))
        graph[b].append((a, c))
    INF = 1 << 50
    full = (1 << K - 1) - 1
    dp = [None] * (full + 1)
    for S in range(1, full + 1):
        dist = [INF] * N
        if S & S - 1 == 0:
            dist[S.bit_length() - 1] = 0
        # 2 つに分ける
        A = S - 1 & S
        while A * 2 >= S or A:
            B = S ^ A
            if A < B:
                break
            x, y = dp[A], dp[B]
            for v in range(N):
                d = x[v] + y[v]
                if d < dist[v]:
                    dist[v] = d
            A = A - 1 & S
        # ダイクストラ法
        heap = [d << 12 | v for v, d in enumerate(dist) if d < INF]
        heapify(heap)
        while heap:
            x = heappop(heap)
            v, d = x & 4095, x >> 12
            if d > dist[v]:
                continue
            for u, c in graph[v]:
                nd = d + c
                if nd < dist[u]:
                    dist[u] = nd
                    heappush(heap, nd << 12 | u)
        dp[S] = dist
    print("\n".join(map(str, dp[full][K - 1:])))


main()
