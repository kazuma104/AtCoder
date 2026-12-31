import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(data[1::2], data[2::2]):
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    dp = [1] * (N + 1)  # 次数 4 にできなければ、葉として 1
    best = -1
    for v in reversed(order):
        sizes = sorted([dp[u] for u in graph[v] if u != parent[v]], reverse=True)
        if len(sizes) >= 4:
            best = max(best, 1 + sum(sizes[:4]))
        if len(sizes) >= 3:
            dp[v] = 1 + sum(sizes[:3])
            if v != 1:
                best = max(best, dp[v] + 1)
    print(best)


main()
