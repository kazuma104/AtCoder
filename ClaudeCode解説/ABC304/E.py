import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    pos = 2
    for _ in range(M):
        parent[find(data[pos])] = find(data[pos + 1])
        pos += 2
    bad = set()
    for _ in range(data[pos]):
        x, y = find(data[pos + 1]), find(data[pos + 2])
        bad.add((x, y) if x < y else (y, x))
        pos += 2
    pos += 1
    out = []
    for _ in range(data[pos]):
        p, q = find(data[pos + 1]), find(data[pos + 2])
        out.append("No" if ((p, q) if p < q else (q, p)) in bad else "Yes")
        pos += 2
    print("\n".join(out))


main()
