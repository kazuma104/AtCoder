import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    d = data[1:1 + N]
    graph = [[] for _ in range(N)]
    for i in range(1 + N, len(data), 3):
        u, v, w = data[i] - 1, data[i + 1] - 1, data[i + 2]
        graph[u].append((v, w))
        graph[v].append((u, w))

    parent = [-1] * N
    parent_w = [0] * N
    order = [0]
    for v in order:
        for c, w in graph[v]:
            if c != parent[v]:
                parent[c] = v
                parent_w[c] = w
                order.append(c)

    INF = 10**18
    base = [0] * N  # 子の free の合計
    gains = [[] for _ in range(N)]
    for v in reversed(order):
        good = sorted(gains[v], reverse=True)
        free = base[v] + sum(good[:d[v]])
        used = base[v] + sum(good[:d[v] - 1]) if d[v] > 0 else -INF
        p = parent[v]
        if p < 0:
            print(free)
            return
        base[p] += free
        gain = used + parent_w[v] - free
        if gain > 0:
            gains[p].append(gain)


main()
