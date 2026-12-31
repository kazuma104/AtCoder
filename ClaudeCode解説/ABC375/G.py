import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A, B, C = data[2::3], data[3::3], data[4::3]
    graph = [[] for _ in range(N + 1)]
    for a, b, c in zip(A, B, C):
        graph[a].append((b, c))
        graph[b].append((a, c))
    INF = 1 << 60

    def dijkstra(s):
        dist = [INF] * (N + 1)
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            for u, c in graph[v]:
                if d + c < dist[u]:
                    dist[u] = d + c
                    heappush(heap, (d + c, u))
        return dist

    d, e = dijkstra(1), dijkstra(N)
    D = d[N]
    used = []  # (左はし, 右はし, 辺の番号)
    for i in range(M):
        a, b, c = A[i], B[i], C[i]
        if d[a] + c + e[b] == D:
            used.append((d[a], d[b], i))
        elif d[b] + c + e[a] == D:
            used.append((d[b], d[a], i))
    used.sort()
    ans = ["No"] * M
    right = 0  # 前の区間の右はしの最大
    for k, (l, r, i) in enumerate(used):
        if right <= l and (k + 1 == len(used) or used[k + 1][0] >= r):
            ans[i] = "Yes"
        right = max(right, r)
    print("\n".join(ans))


main()
