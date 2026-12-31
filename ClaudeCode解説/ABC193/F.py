import sys


def main():
    N = int(sys.stdin.readline())
    S, T = N * N, N * N + 1

    # マスの番号。黒は全部 S、白は全部 T にまとめる
    node = []
    for i in range(N):
        for j, c in enumerate(sys.stdin.readline().strip()):
            if c == "?":
                node.append(i * N + j)
            elif (c == "B") == ((i + j) % 2 == 0):  # 反転後に黒
                node.append(S)
            else:
                node.append(T)

    # 辺 e の逆向きは e ^ 1
    graph = [[] for _ in range(N * N + 2)]
    to, cap = [], []
    for v in range(N * N):
        for u in ([v + 1] if v % N < N - 1 else []) + ([v + N] if v < N * N - N else []):
            a, b = node[v], node[u]
            if a != b:
                graph[a].append(len(to))
                to.append(b)
                cap.append(1)
                graph[b].append(len(to))
                to.append(a)
                cap.append(1)

    flow = 0
    while True:
        # BFS で S からの距離を求める
        level = [-1] * len(graph)
        level[S] = 0
        queue = [S]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[T] < 0:
            break
        # 距離が 1 ずつ増える道に、1 ずつ流す
        used = [0] * len(graph)  # 調べ終わった辺の数
        path = []
        v = S
        while True:
            if v == T:
                for e in path:
                    cap[e] -= 1
                    cap[e ^ 1] += 1
                flow += 1
                path = []
                v = S
            elif used[v] < len(graph[v]):
                e = graph[v][used[v]]
                if cap[e] and level[to[e]] == level[v] + 1:
                    path.append(e)
                    v = to[e]
                else:
                    used[v] += 1
            elif path:  # 行き止まりなので1つ戻る
                e = path.pop()
                v = to[e ^ 1]
                used[v] += 1
            else:
                break
    print(2 * N * (N - 1) - flow)


main()
