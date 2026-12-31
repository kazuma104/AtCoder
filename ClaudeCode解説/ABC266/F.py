import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 1 + 2 * N, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    degree = [len(g) for g in graph]
    parent = [0] * (N + 1)  # 取り除いたときに残っていた隣
    removed = [False] * (N + 1)
    order = [v for v in range(1, N + 1) if degree[v] == 1]
    for v in order:
        removed[v] = True
        for to in graph[v]:
            if not removed[to]:
                parent[v] = to
                degree[to] -= 1
                if degree[to] == 1:
                    order.append(to)
    root = list(range(N + 1))  # どの輪の頂点から生えているか
    for v in reversed(order):
        root[v] = root[parent[v]]
    q = data[1 + 2 * N]
    queries = data[2 + 2 * N:]
    out = []
    for i in range(0, 2 * q, 2):
        out.append("Yes" if root[queries[i]] == root[queries[i + 1]] else "No")
    print("\n".join(out))


main()
