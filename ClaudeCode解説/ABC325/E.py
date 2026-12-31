import sys
import numpy as np


def dijkstra(cost, start):
    n = len(cost)
    INF = 10**18
    dist = np.full(n, INF, dtype=np.int64)
    dist[start] = 0
    waiting = dist.copy()  # 決まった都市は INF にする
    for _ in range(n):
        v = int(waiting.argmin())
        better = dist[v] + cost[v]
        mask = better < dist
        dist[mask] = better[mask]
        waiting[mask] = better[mask]
        waiting[v] = INF
    return dist


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, A, B, C = data[:4].tolist()
D = data[4:].reshape(N, N)
car = dijkstra(D * A, 0)
train = dijkstra(D * B + C, N - 1)
print((car + train).min())
