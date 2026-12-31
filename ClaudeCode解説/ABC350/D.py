import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))
    size = [1] * (N + 1)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for i in range(2, 2 + 2 * M, 2):
        a, b = find(data[i]), find(data[i + 1])
        if a != b:
            parent[a] = b
            size[b] += size[a]
    total = sum(size[v] * (size[v] - 1) // 2 for v in range(1, N + 1) if parent[v] == v)
    print(total - M)


main()
