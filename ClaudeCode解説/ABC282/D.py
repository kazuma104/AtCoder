import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(M):
        u, v = data[2 + 2 * i], data[3 + 2 * i]
        graph[u].append(v)
        graph[v].append(u)
    color = [-1] * (N + 1)
    ans = N * (N - 1) // 2 - M
    for s in range(1, N + 1):
        if color[s] >= 0:
            continue
        color[s] = 0
        queue = [s]
        for v in queue:
            for u in graph[v]:
                if color[u] < 0:
                    color[u] = 1 - color[v]
                    queue.append(u)
                elif color[u] == color[v]:
                    print(0)
                    return
        black = sum(color[v] for v in queue)
        white = len(queue) - black
        ans -= black * (black - 1) // 2 + white * (white - 1) // 2
    print(ans)


main()
