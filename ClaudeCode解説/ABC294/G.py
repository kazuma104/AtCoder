import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    weight = [0] * N
    pos = 1
    ends = [None]
    for i in range(1, N):
        u, v, w = data[pos:pos + 3]
        pos += 3
        graph[u].append(v)
        graph[v].append(u)
        weight[i] = w
        ends.append((u, v))
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * (N + 1)
    for v in reversed(order):
        size[parent[v]] += size[v]
    # 重い子を先に訪れる順番の番号を付ける
    head = [0] * (N + 1)
    number = [0] * (N + 1)
    head[1] = 1
    number[1] = 1
    for v in order:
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

    tree = [0] * (N + 2)

    def add(i, d):
        while i <= N:
            tree[i] += d
            i += i & -i

    def depth(v):
        i = number[v]
        s = 0
        while i:
            s += tree[i]
            i &= i - 1
        return s

    child = [0] * N  # 辺の下側の頂点
    for i in range(1, N):
        u, v = ends[i]
        c = v if parent[v] == u else u
        child[i] = c
        add(number[c], weight[i])
        add(number[c] + size[c], -weight[i])

    out = []
    Q = data[pos]
    pos += 1
    for _ in range(Q):
        t, a, b = data[pos:pos + 3]
        pos += 3
        if t == 1:
            d = b - weight[a]
            weight[a] = b
            c = child[a]
            add(number[c], d)
            add(number[c] + size[c], -d)
        else:
            u, v = a, b
            while head[u] != head[v]:
                # 番号の大きい方の head は、もう片方の祖先ではない
                if number[u] > number[v]:
                    u = parent[head[u]]
                else:
                    v = parent[head[v]]
            top = u if number[u] < number[v] else v
            out.append(depth(a) + depth(b) - 2 * depth(top))
    print("\n".join(map(str, out)))


main()
