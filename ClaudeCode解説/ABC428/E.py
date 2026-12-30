import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(data[1::2], data[2::2]):
        graph[a].append(b)
        graph[b].append(a)

    def bfs(s):
        dist = [-1] * (N + 1)
        dist[s] = 0
        queue = [s]
        for v in queue:
            d = dist[v] + 1
            for u in graph[v]:
                if dist[u] < 0:
                    dist[u] = d
                    queue.append(u)
        far = dist[queue[-1]]
        i = N
        while dist[i] != far:  # 同じ距離なら、番号が一番大きいもの
            i -= 1
        return dist, i

    _, u = bfs(1)
    du, v = bfs(u)
    dv, _ = bfs(v)
    if u < v:
        u, v, du, dv = v, u, dv, du  # u の番号の方を大きくする
    print("\n".join([str(u if a >= b else v) for a, b in zip(du[1:], dv[1:])]))


main()
