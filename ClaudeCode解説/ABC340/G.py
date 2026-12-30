import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MOD = 998244353
    A = data[1:N + 1]
    graph = [[] for _ in range(N)]
    for i in range(N + 1, len(data), 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
    # 頂点を、訪れた順番の番号に直す
    number = [0] * N
    order = []
    up = [0] * N  # 親（新しい番号）
    parent = [-1] * N
    stack = [0]
    while stack:
        v = stack.pop()
        number[v] = len(order)
        if parent[v] >= 0:
            up[number[v]] = number[parent[v]]
        order.append(v)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)
    # LCA(a, b) (a < b) = 番号 a+1 〜 b の頂点の、親の番号の最小値
    table = [up]
    k = 1
    while 2 * k <= N:
        t = table[-1]
        table.append([t[i] if t[i] < t[i + k] else t[i + k] for i in range(N - 2 * k + 1)])
        k *= 2

    def lca(a, b):
        if a == b:
            return a
        k = (b - a).bit_length() - 1
        t = table[k]
        x, y = t[a + 1], t[b + 1 - (1 << k)]
        return x if x < y else y

    group = [[] for _ in range(N + 1)]
    color = [0] * N
    for i, v in enumerate(order):
        color[i] = A[v]
        group[A[v]].append(i)
    ans = 0
    for c in range(1, N + 1):
        g = group[c]
        if not g:
            continue
        nodes = set(g)
        for a, b in zip(g, g[1:]):
            nodes.add(lca(a, b))
        nodes = sorted(nodes)
        product = {v: 1 for v in nodes}  # Π (1 + dp[子])
        total = {v: 0 for v in nodes}  # Σ dp[子]
        for i in range(len(nodes) - 1, -1, -1):  # 下から
            v = nodes[i]
            p = product[v]
            if color[v] == c:
                ans += p
                dp = p
            else:
                ans += p - 1 - total[v]
                dp = p - 1
            if i > 0:
                w = lca(nodes[i - 1], v)  # 補助木での親
                product[w] = product[w] * (1 + dp) % MOD
                total[w] += dp
    print(ans % MOD)


main()
