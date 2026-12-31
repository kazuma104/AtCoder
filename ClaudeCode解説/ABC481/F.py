import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 3 * M, 3):
        graph[data[i]].append((data[i + 1], data[i + 2]))
    score = [-1] * (N + 1)
    score[1] = 0
    groups = [[1]]
    for group in groups:
        boxes = [[] for _ in range(10)]
        for v in group:
            for u, c in graph[v]:
                if score[u] < 0:
                    boxes[c].append(u)
        base = score[group[0]] * 10
        for c in range(1, 10):
            new = []
            for u in boxes[c]:
                if score[u] < 0:
                    score[u] = (base + c) % MOD
                    new.append(u)
            if new:
                groups.append(new)
    print("\n".join(map(str, score[2:])))


main()
