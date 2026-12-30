import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, E = data[:3]
    U = [u if u <= N else 0 for u in data[3:3 + 2 * E:2]]  # 発電所は全部 0
    V = [v if v <= N else 0 for v in data[4:3 + 2 * E:2]]
    X = [x - 1 for x in data[4 + 2 * E:]]
    parent = list(range(N + 1))
    size = [1] * (N + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def unite(i):
        a, b = find(U[i]), find(V[i])
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

    cut = [False] * E
    for x in X:
        cut[x] = True
    for i in range(E):
        if not cut[i]:
            unite(i)
    ans = []
    for x in reversed(X):
        ans.append(size[find(0)] - 1)
        unite(x)
    print("\n".join(map(str, reversed(ans))))


main()
