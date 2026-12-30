import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0] + data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(3, len(data), 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)

    def farthest(s):
        dist = [-1] * (N + 1)
        dist[s] = 0
        queue = [s]
        for v in queue:
            for u in graph[v]:
                if dist[u] < 0:
                    dist[u] = dist[v] + 1
                    queue.append(u)
        return max(dist)

    print(farthest(1) + farthest(N) + 1)


main()
