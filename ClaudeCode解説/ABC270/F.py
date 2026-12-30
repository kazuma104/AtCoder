import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    edges = []  # (費用, 頂点, 頂点, 種類)
    for i in range(N):
        edges.append((data[2 + i], i, N, 1))  # 空
        edges.append((data[2 + N + i], i, N + 1, 2))  # 海
    for i in range(2 + 2 * N, 2 + 2 * N + 3 * M, 3):
        edges.append((data[i + 2], data[i] - 1, data[i + 1] - 1, 0))
    edges.sort()

    best = 10**18
    for use in range(4):  # 1 のビットが空、2 のビットが海
        rest = N - 1 + bin(use).count("1")  # 必要な辺の数
        parent = list(range(N + 2))
        total = 0
        for cost, a, b, kind in edges:
            if kind and not use & kind:
                continue
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            while parent[b] != b:
                parent[b] = parent[parent[b]]
                b = parent[b]
            if a != b:
                parent[a] = b
                total += cost
                rest -= 1
                if rest == 0:
                    best = min(best, total)
                    break
    print(best)


main()
