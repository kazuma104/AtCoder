import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:N + 1]
    values = sorted(set(A[1:]))
    rank = {a: i for i, a in enumerate(values, 1)}
    graph = [[] for _ in range(N + 1)]
    for i in range(N + 1, 3 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)

    SIZE = len(values)
    TOP = 1 << SIZE.bit_length()
    tree = [0] * (SIZE + 1)

    def change(x, d):
        while x <= SIZE:
            tree[x] += d
            x += x & -x

    def kth(k):  # k 番目に小さい数
        x = 0
        step = TOP
        while step:
            if x + step <= SIZE and tree[x + step] < k:
                x += step
                k -= tree[x]
            step >>= 1
        return values[x]

    parent = [0] * (N + 1)
    depth = [0] * (N + 1)
    depth[1] = 1
    result = [0] * (N + 1)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        if v < 0:  # 頂点から出る
            change(rank[A[~v]], -1)
            continue
        order.append(v)
        change(rank[A[v]], 1)
        stack.append(~v)
        leaf = True
        for to in graph[v]:
            if to != parent[v]:
                leaf = False
                parent[to] = v
                depth[to] = depth[v] + 1
                stack.append(to)
        if leaf:
            d = depth[v]
            result[v] = (kth((d + 1) // 2) + kth(d // 2 + 1)) // 2

    for v in reversed(order[1:]):
        p = parent[v]
        if result[p] == 0:
            result[p] = result[v]
        elif depth[p] % 2 == 1:  # 先手の番
            result[p] = max(result[p], result[v])
        else:
            result[p] = min(result[p], result[v])
    print(result[1])


main()
