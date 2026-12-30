import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    depth = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                depth[u] = depth[v] + 1
                order.append(u)
    size = [1] * (N + 1)
    inner = [0] * (N + 1)
    for v in reversed(order):
        p = parent[v]
        size[p] += size[v]
        inner[p] += inner[v] + size[v]
    whole = [0] * (N + 1)
    whole[1] = inner[1]
    # 重い子が続くように番号を付ける
    head = [0] * (N + 1)
    number = [0] * (N + 1)
    vertex = [0] * (N + 1)  # 番号 → 頂点
    head[1] = 1
    for v in order:
        if v > 1:
            whole[v] = whole[parent[v]] + N - 2 * size[v]
        vertex[number[v]] = v
        heavy = 0
        for u in graph[v]:
            if u != parent[v] and (heavy == 0 or size[u] > size[heavy]):
                heavy = u
        now = number[v] + 1
        if heavy:
            head[heavy] = head[v]
            number[heavy] = now
            now += size[heavy]
        for u in graph[v]:
            if u != parent[v] and u != heavy:
                head[u] = u
                number[u] = now
                now += size[u]

    out = []
    pos = 2 * N
    for _ in range(data[2 * N - 1]):
        L, R = data[pos], data[pos + 1]
        pos += 2
        if L == R:
            out.append(whole[L])
            continue
        if depth[L] < depth[R]:
            L, R = R, L
        u, v = L, R
        while head[u] != head[v]:
            if number[u] > number[v]:
                u = parent[head[u]]
            else:
                v = parent[head[v]]
        d = depth[L] + depth[R] - 2 * min(depth[u], depth[v])
        up = (d - 1) // 2
        # L から up だけ上る
        m = L
        k = up
        while k > depth[m] - depth[head[m]]:
            k -= depth[m] - depth[head[m]] + 1
            m = parent[head[m]]
        m = vertex[number[m] - k]
        near_l = whole[L] - (whole[m] - inner[m]) - (N - size[m]) * up
        near_r = whole[R] - inner[m] - size[m] * (d - up)
        out.append(near_l + near_r)
    print("\n".join(map(str, out)))


main()
