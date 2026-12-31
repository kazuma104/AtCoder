import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    pos = 1
    for _ in range(N - 1):
        x, y = data[pos], data[pos + 1]
        graph[x].append(y)
        graph[y].append(x)
        pos += 2

    # 根(頂点1)から順に、深さと親を調べる。根の親は 0 とする
    depth = [0] * (N + 1)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                depth[u] = depth[v] + 1
                order.append(u)

    # up[k][v] = v の 2^k 個上の祖先
    up = [parent]
    for _ in range(N.bit_length()):
        last = up[-1]
        up.append([last[p] for p in last])

    Q = data[pos]
    pos += 1
    out = []
    for _ in range(Q):
        a, b = data[pos], data[pos + 1]
        pos += 2
        x, y = a, b
        if depth[x] < depth[y]:
            x, y = y, x
        gap = depth[x] - depth[y]  # 深さをそろえる
        k = 0
        while gap:
            if gap & 1:
                x = up[k][x]
            gap >>= 1
            k += 1
        if x != y:
            for table in reversed(up):
                if table[x] != table[y]:
                    x, y = table[x], table[y]
            x = parent[x]
        out.append(depth[a] + depth[b] - 2 * depth[x] + 1)
    print("\n".join(map(str, out)))


main()
