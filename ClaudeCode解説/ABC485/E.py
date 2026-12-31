import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    roads = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 3 * M, 3):
        roads[data[i]].append((data[i + 1], data[i + 2]))
    first = [-1] * (N + 1)
    second = [-1] * (N + 1)
    first[1] = 0
    queue = [(1, 0, 0)]  # 都市、最後の色、本数
    for v, c, d in queue:
        if v == N:
            print(d)
            return
        rest = []
        for u, x in roads[v]:
            if x == c:
                rest.append((u, x))
            elif first[u] < 0:
                first[u] = x
                queue.append((u, x, d + 1))
            elif first[u] != x and second[u] < 0:
                second[u] = x
                queue.append((u, x, d + 1))
        roads[v] = rest
    print(-1)


main()
