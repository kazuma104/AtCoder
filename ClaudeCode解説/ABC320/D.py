import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 4 * M, 4):
        a, b, x, y = data[i:i + 4]
        graph[a].append((b, x, y))
        graph[b].append((a, -x, -y))
    place = [None] * (N + 1)
    place[1] = (0, 0)
    queue = [1]
    for v in queue:
        s, t = place[v]
        for u, x, y in graph[v]:
            if place[u] is None:
                place[u] = (s + x, t + y)
                queue.append(u)
    for p in place[1:]:
        print("undecidable" if p is None else f"{p[0]} {p[1]}")


main()
