import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    bridges = [(data[i] - 1, data[i + 1] - 1, data[i + 2]) for i in range(2, 2 + 3 * M, 3)]
    INF = 1 << 50
    dist = np.full((N, N), INF, dtype=np.int64)
    dist[np.arange(N), np.arange(N)] = 0
    for u, v, t in bridges:
        if t < dist[u, v]:
            dist[u, v] = dist[v, u] = t
    for k in range(N):
        np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1], out=dist)
    D = dist.tolist()
    p = 2 + 3 * M
    Q = data[p]
    p += 1
    out = []
    for _ in range(Q):
        K = data[p]
        chosen = [bridges[b - 1] for b in data[p + 1:p + 1 + K]]
        p += 1 + K
        best = [{} for _ in range(1 << K)]  # 集合 -> {今いる島: 時間}
        best[0][0] = 0
        for S in range((1 << K) - 1):
            now = best[S].items()
            for i, (u, v, t) in enumerate(chosen):
                if S >> i & 1:
                    continue
                to_u = min(d + D[x][u] for x, d in now) + t  # u から渡って v に出る
                to_v = min(d + D[x][v] for x, d in now) + t
                after = best[S | 1 << i]
                if to_u < after.get(v, INF):
                    after[v] = to_u
                if to_v < after.get(u, INF):
                    after[u] = to_v
        out.append(min(d + D[x][N - 1] for x, d in best[-1].items()))
    print("\n".join(map(str, out)))


main()
