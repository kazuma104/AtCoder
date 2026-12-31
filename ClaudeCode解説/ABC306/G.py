import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        N, M = data[pos], data[pos + 1]
        pos += 2
        go = [[] for _ in range(N + 1)]
        back = [[] for _ in range(N + 1)]
        for i in range(pos, pos + 2 * M, 2):
            go[data[i]].append(data[i + 1])
            back[data[i + 1]].append(data[i])
        pos += 2 * M

        def bfs(graph):
            dist = [-1] * (N + 1)
            dist[1] = 0
            queue = [1]
            for v in queue:
                for u in graph[v]:
                    if dist[u] < 0:
                        dist[u] = dist[v] + 1
                        queue.append(u)
            return dist

        d, r = bfs(go), bfs(back)
        g = 0
        for u in range(1, N + 1):
            if d[u] >= 0 and r[u] >= 0:
                for v in go[u]:
                    if r[v] >= 0:
                        g = gcd(g, d[u] + 1 - d[v])
        if g:
            for p in (2, 5):
                while g % p == 0:
                    g //= p
        out.append("Yes" if g == 1 else "No")
    print("\n".join(out))


main()
