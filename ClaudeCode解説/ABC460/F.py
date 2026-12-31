import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    number = [-1] * (N + 1)  # 深さ優先探索の順の番号
    depth = [0] * N
    upper = [0] * N  # 親の深さ
    stack = [(1, 0)]
    k = 0
    while stack:
        v, d = stack.pop()
        number[v] = k
        depth[k] = d
        upper[k] = d - 1
        k += 1
        for u in graph[v]:
            if number[u] < 0:
                stack.append((u, d + 1))
    table = [upper]
    j = 1
    while 2 * j <= N:
        t = table[-1]
        table.append([x if x < y else y for x, y in zip(t, t[j:])])
        j *= 2

    def distance(u, v):
        if u == v:
            return 0
        if u > v:
            u, v = v, u
        h = (v - u).bit_length() - 1
        t = table[h]
        x, y = t[u + 1], t[v + 1 - (1 << h)]
        return depth[u] + depth[v] - 2 * (x if x < y else y)

    size = 1 << (N - 1).bit_length()
    first = [-1] * (2 * size)  # 一番遠い 2 頂点（黒がなければ -1）
    second = [-1] * (2 * size)
    length = [0] * (2 * size)

    def merge(v):
        l, r = 2 * v, 2 * v + 1
        if first[l] < 0:
            l, r = r, l
        a, b, best = first[l], second[l], length[l]
        if first[r] >= 0:
            c, d = first[r], second[r]
            p, q = a, b
            if length[r] > best:
                p, q, best = c, d, length[r]
            for x in (a, b):
                for y in (c, d):
                    z = distance(x, y)
                    if z > best:
                        p, q, best = x, y, z
            a, b = p, q
        first[v], second[v], length[v] = a, b, best

    for v in range(N):
        first[size + v] = second[size + v] = v
    for v in range(size - 1, 0, -1):
        merge(v)
    out = []
    for x in data[2 * N:]:
        v = number[x] + size
        first[v] = second[v] = -1 if first[v] >= 0 else v - size
        v >>= 1
        while v:
            merge(v)
            v >>= 1
        out.append(length[1])
    print("\n".join(map(str, out)))


main()
