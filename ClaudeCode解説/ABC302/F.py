import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    # 1〜M は数、M+1〜M+N は集合
    graph = [[] for _ in range(N + M + 1)]
    pos = 2
    for i in range(M + 1, M + N + 1):
        count = data[pos]
        graph[i] = data[pos + 1:pos + 1 + count]
        pos += 1 + count
        for x in graph[i]:
            graph[x].append(i)
    dist = [-1] * (N + M + 1)
    dist[1] = 0
    queue = [1]
    for v in queue:
        for u in graph[v]:
            if dist[u] < 0:
                dist[u] = dist[v] + 1
                queue.append(u)
    print(dist[M] // 2 - 1 if dist[M] > 0 else -1)


main()
