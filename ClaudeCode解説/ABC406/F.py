import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    enter = [0] * (N + 1)  # 訪れた順番（1 から）
    size = [1] * (N + 1)
    parent = [0] * (N + 1)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        order.append(v)
        enter[v] = len(order)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)
    for v in reversed(order):
        size[parent[v]] += size[v]
    bit = [i & -i for i in range(N + 1)]  # 最初は全部 1
    total = N
    p = 2 * N - 1
    out = []
    j = p + 1
    for _ in range(data[p]):
        if data[j] == 1:
            i, w = enter[data[j + 1]], data[j + 2]
            j += 3
            total += w
            while i <= N:
                bit[i] += w
                i += i & -i
        else:
            y = data[j + 1]
            j += 2
            u, v = data[2 * y - 1], data[2 * y]
            if parent[u] == v:
                v = u  # v を子の側にする
            s = 0
            i = enter[v] + size[v] - 1
            while i:
                s += bit[i]
                i &= i - 1
            i = enter[v] - 1
            while i:
                s -= bit[i]
                i &= i - 1
            out.append(abs(total - 2 * s))
    print("\n".join(map(str, out)))


main()
