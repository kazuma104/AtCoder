import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    around = [[] for _ in range(N + 1)]
    for u, v in zip(data[1::2], data[2::2]):
        around[u].append(v)
        around[v].append(u)
    degree = [len(a) for a in around]
    best = 0
    for c in range(1, N + 1):
        sizes = sorted([degree[v] for v in around[c]], reverse=True)
        for x, d in enumerate(sizes, 1):
            if d >= 2:  # y = d - 1 は 1 以上
                best = max(best, 1 + x * d)
    print(N - best)


main()
