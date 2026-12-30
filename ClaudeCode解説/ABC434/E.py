import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    number = {}  # 座標 -> 頂点の番号
    parent = []
    edges = []

    def get(x):
        if x not in number:
            number[x] = len(parent)
            parent.append(len(parent))
        return number[x]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, r in zip(data[1::2], data[2::2]):
        a, b = get(x - r), get(x + r)
        edges.append(a)
        parent[find(a)] = find(b)
    n = len(parent)
    vertex, edge = [0] * n, [0] * n
    for v in range(n):
        vertex[find(v)] += 1
    for a in edges:
        edge[find(a)] += 1
    print(sum(min(v, e) for v, e in zip(vertex, edge)))


main()
