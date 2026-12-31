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

    extra = []  # あまったケーブル
    for i in range(1, M + 1):
        a, b = data[2 * i], data[2 * i + 1]
        x, y = find(a), find(b)
        if x == y:
            extra.append((i, a, b))
        else:
            parent[x] = y
    groups = [v for v in range(1, N + 1) if parent[v] == v]
    print(len(groups) - 1)
    out = []
    for i, a, b in extra:
        if len(groups) == 1:
            break
        r = find(a)
        x = groups.pop()
        if find(x) == r:
            y = groups.pop()
            groups.append(x)
            x = y
        out.append(f"{i} {b} {x}")
        parent[find(x)] = r
    if out:
        print("\n".join(out))


main()
