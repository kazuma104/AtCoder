import sys
from bisect import bisect_left
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))

    def farthest(N, edges):  # 頂点ごとの、一番遠い頂点までの距離
        graph = [[] for _ in range(N + 1)]
        for u, v in zip(edges[::2], edges[1::2]):
            graph[u].append(v)
            graph[v].append(u)

        def bfs(s):
            dist = [-1] * (N + 1)
            dist[s] = 0
            queue = [s]
            for v in queue:
                for u in graph[v]:
                    if dist[u] < 0:
                        dist[u] = dist[v] + 1
                        queue.append(u)
            return dist, queue[-1]

        _, s = bfs(1)
        one, t = bfs(s)
        two, _ = bfs(t)
        return [max(x, y) for x, y in zip(one[1:], two[1:])]

    N1 = data[0]
    a = farthest(N1, data[1:2 * N1 - 1])
    N2 = data[2 * N1 - 1]
    b = sorted(farthest(N2, data[2 * N1:]))
    D = max(max(a), max(b))
    total = [0] + list(accumulate(b))
    ans = 0
    for x in a:
        k = bisect_left(b, D - x - 1)  # b[k] 以後は、新しい辺を通る方が長いか同じ
        ans += D * k + total[N2] - total[k] + (x + 1) * (N2 - k)
    print(ans)


main()
