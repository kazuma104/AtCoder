import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    C = [0] + data[2 * N - 1:]

    def search(s, block):  # s から block を通らずに広げる
        parent = {s: block}
        depth = {s: 0}
        order = [s]
        for v in order:
            for u in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    depth[u] = depth[v] + 1
                    order.append(u)
        return order, parent, depth

    a = search(1, 0)[0][-1]
    order, parent, depth = search(a, 0)
    path = [order[-1]]
    while path[-1] != a:
        path.append(parent[path[-1]])
    D = len(path) - 1
    m = path[D // 2]
    if D % 2 == 0:
        branches = [(u, m) for u in graph[m]]
        need = D // 2 - 1
    else:
        n = path[D // 2 + 1]
        branches = [(m, n), (n, m)]
        need = D // 2
    count = {}  # 前の枝までの、色ごとの個数
    ans = 0
    for s, block in branches:
        order, parent, depth = search(s, block)
        colors = [C[v] for v in order if depth[v] == need]
        for c in colors:
            ans += count.get(c, 0)
        for c in colors:
            count[c] = count.get(c, 0) + 1
    print(ans)


main()
