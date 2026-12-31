import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    bigger = [[] for _ in range(N + 1)]  # 自分より大きい隣
    smaller = [[] for _ in range(N + 1)]
    for u, v in zip(data[2::2], data[3::2]):
        bigger[u].append(v)
        smaller[v].append(u)
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    groups = 0
    outside = 0
    counted = [False] * (N + 1)
    for k in range(1, N + 1):
        groups += 1
        for u in smaller[k]:
            u = find(u)
            if u != k:
                parent[u] = k
                groups -= 1
        if counted[k]:
            outside -= 1
        for u in bigger[k]:
            if not counted[u]:
                counted[u] = True
                outside += 1
        print(outside if groups == 1 else -1)


main()
