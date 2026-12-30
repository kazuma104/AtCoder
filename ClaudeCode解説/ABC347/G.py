import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    INF = 10**9
    s = 4 * N * N
    t = s + 1
    graph = [[] for _ in range(t + 1)]  # 辺の番号
    to = []
    cap = []

    def add(u, v, c, back=0):
        graph[u].append(len(to))
        to.append(v)
        cap.append(c)
        graph[v].append(len(to))
        to.append(u)
        cap.append(back)

    for i in range(N * N):
        for k in range(4):  # 頂点 4i + k は「値が k + 2 以上」
            v = 4 * i + k
            if k < 3:
                add(v + 1, v, INF)
            if A[i] > 0:
                if A[i] >= k + 2:
                    add(s, v, INF)
                else:
                    add(v, t, INF)
        x, y = divmod(i, N)
        for j in ([i + 1] if y + 1 < N else []) + ([i + N] if x + 1 < N else []):
            for a in range(4):
                add(4 * i + a, 4 * j + a, 1, 1)
                for b in range(a):
                    add(4 * i + a, 4 * j + b, 2)
                    add(4 * j + a, 4 * i + b, 2)

    while True:  # Dinic 法
        level = [-1] * (t + 1)
        level[s] = 0
        queue = [s]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[t] < 0:
            break
        index = [0] * (t + 1)
        path = []  # 今の道の辺
        v = s
        while True:
            if v == t:
                f = min(cap[e] for e in path)
                for e in path:
                    cap[e] -= f
                    cap[e ^ 1] += f
                k = next(k for k, e in enumerate(path) if cap[e] == 0)
                v = to[path[k] ^ 1]
                del path[k:]
                continue
            while index[v] < len(graph[v]):
                e = graph[v][index[v]]
                if cap[e] and level[to[e]] == level[v] + 1:
                    break
                index[v] += 1
            if index[v] < len(graph[v]):
                path.append(e)
                v = to[e]
            elif path:
                level[v] = -1
                v = to[path.pop() ^ 1]
            else:
                break

    # 始点側にある頂点の数から、値を決める
    for i in range(N):
        print(*[1 + sum(level[4 * (i * N + j) + k] >= 0 for k in range(4)) for j in range(N)])


main()
