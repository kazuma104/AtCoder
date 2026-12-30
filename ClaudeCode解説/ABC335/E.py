import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = [0] + data[2:2 + N]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    edges = []
    for i in range(2 + N, 2 + N + 2 * M, 2):
        u, v = data[i], data[i + 1]
        if A[u] == A[v]:
            parent[find(u)] = find(v)
        elif A[u] < A[v]:
            edges.append((A[u], u, v))
        else:
            edges.append((A[v], v, u))
    edges.sort()
    dp = [0] * (N + 1)
    dp[find(1)] = 1
    for _, u, v in edges:
        u, v = find(u), find(v)
        if dp[u] > 0 and dp[u] + 1 > dp[v]:
            dp[v] = dp[u] + 1
    print(dp[find(N)])


main()
