import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U, V = data[2:2 + 2 * M:2], data[3:2 + 2 * M:2]
    near = [set() for _ in range(N + 1)]
    for u, v in zip(U, V):
        near[u].add(v)
        near[v].add(u)
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    edges = M
    out = []
    for x in data[3 + 2 * M:]:
        a, b = find(U[x - 1]), find(V[x - 1])
        if a != b:
            if len(near[a]) < len(near[b]):
                a, b = b, a
            parent[b] = a
            near[a].discard(b)
            near[b].discard(a)
            edges -= 1
            big = near[a]
            for u in near[b]:
                near[u].discard(b)
                if u in big:
                    edges -= 1
                else:
                    big.add(u)
                    near[u].add(a)
            near[b] = set()
        out.append(edges)
    print("\n".join(map(str, out)))


main()
