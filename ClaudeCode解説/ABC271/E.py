import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
roads = [tuple(map(int, input().split())) for _ in range(M)]
INF = 10**18
dist = [INF] * (N + 1)
dist[1] = 0
for e in map(int, input().split()):
    a, b, c = roads[e - 1]
    dist[b] = min(dist[b], dist[a] + c)
print(dist[N] if dist[N] < INF else -1)
