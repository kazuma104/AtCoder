import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    left = [0] * (N + 1)  # a の頂点の相手
    right = [0] * (N + 1)  # b の頂点の相手
    size = 0
    while True:
        # 幅優先探索で、a の頂点の深さを決める
        depth = [-1] * (N + 1)
        queue = [v for v in range(1, N + 1) if left[v] == 0]
        for v in queue:
            depth[v] = 0
        found = False
        for v in queue:
            for u in graph[v]:
                w = right[u]
                if w == 0:
                    found = True
                elif depth[w] < 0:
                    depth[w] = depth[v] + 1
                    queue.append(w)
        if not found:
            break
        # 深さの順に進む増加道を、重ならないように見つける
        place = [0] * (N + 1)
        for s in range(1, N + 1):
            if left[s]:
                continue
            path = [s]
            while path:
                v = path[-1]
                if place[v] == len(graph[v]):
                    path.pop()
                    continue
                u = graph[v][place[v]]
                place[v] += 1
                w = right[u]
                if w == 0:
                    while path:  # 組を入れかえる
                        v = path.pop()
                        u = graph[v][place[v] - 1]
                        left[v], right[u] = u, v
                    size += 1
                    break
                if depth[w] == depth[v] + 1:
                    path.append(w)
    print(1013 * (2 * N - size))


main()
