import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    n = N * K
    graph = [[] for _ in range(n + 1)]
    for u, v in zip(data[2::2], data[3::2]):
        graph[u].append(v)
        graph[v].append(u)
    parent = [0] * (n + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    total = [1] * (n + 1)  # v と、つながる途中の道の頂点数
    count = [0] * (n + 1)  # 途中の道がある子の個数
    for v in reversed(order):
        size = total[v]
        if size > K or count[v] > 2 or (count[v] == 2 and size < K):
            print("No")
            return
        if size < K:
            total[parent[v]] += size
            count[parent[v]] += 1
    print("Yes" if total[0] == 1 else "No")


main()
