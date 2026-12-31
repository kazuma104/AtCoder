import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, L, S, T = data[:5]
    graph = [[] for _ in range(N + 1)]
    for i in range(5, 5 + 3 * M, 3):
        graph[data[i]].append((data[i + 1], data[i + 2]))
    now = {(1, 0)}
    for _ in range(L):
        now = {(u, c + w) for v, c in now for u, w in graph[v] if c + w <= T}
    print(*sorted({v for v, c in now if c >= S}))


main()
