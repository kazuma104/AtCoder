import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    bit = [0] * (N + 1)

    def count(x):  # 今までに訪れた、x より小さい番号の個数
        x -= 1
        s = 0
        while x:
            s += bit[x]
            x &= x - 1
        return s

    parent = [0] * (N + 1)
    own = [0] * (N + 1)  # small(v, v)
    up = [0] * (N + 1)  # small(v, 親)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        if v > 0:  # 入る前
            order.append(v)
            p = parent[v]
            own[v] = -count(v)
            if p:
                up[v] = -count(p)
            i = v
            while i <= N:
                bit[i] += 1
                i += i & -i
            stack.append(-v)
            for u in graph[v]:
                if u != p:
                    parent[u] = v
                    stack.append(u)
        else:  # 出た後
            v = -v
            own[v] += count(v)
            if parent[v]:
                up[v] += count(parent[v])
    f = [0] * (N + 1)
    f[1] = sum(own)
    for v in order[1:]:
        f[v] = f[parent[v]] - up[v] + (v - 1) - own[v]
    print(*f[1:])


main()
