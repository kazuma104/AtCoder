import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U = data[2:2 + 2 * M:2]
    V = data[3:3 + 2 * M:2]
    once = [False] * M
    for x in data[3 + 2 * M:]:
        once[x - 1] = True
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v, o in zip(U, V, once):
        if not o:
            parent[find(u)] = find(v)
    odd = [0] * (N + 1)  # 辺の本数の偶奇
    for u, v, o in zip(U, V, once):
        if o:
            odd[find(u)] ^= 1
            odd[find(v)] ^= 1
    print("Yes" if sum(odd) in (0, 2) else "No")


main()
