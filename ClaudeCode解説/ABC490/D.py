import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Y = data[:3]
    P = data[3:11]
    graph = [[] for _ in range(N + 1)]
    for i in range(11, 11 + 3 * M, 3):
        u, v, c = data[i], data[i + 1], 1 << (data[i + 2] - 1)
        graph[u].append((v, c))
        graph[v].append((u, c))
    INF = 1 << 30
    ans = INF
    for mask in range(256):
        if sum(P[c] for c in range(8) if mask >> c & 1) > Y:
            continue
        dist = [INF] * (N + 1)
        dist[1] = 0
        queue = [1]
        for v in queue:
            d = dist[v] + 1
            if d >= ans:
                break
            for u, c in graph[v]:
                if mask & c and dist[u] == INF:
                    dist[u] = d
                    queue.append(u)
        ans = min(ans, dist[N])
    print(ans if ans < INF else -1)


main()
