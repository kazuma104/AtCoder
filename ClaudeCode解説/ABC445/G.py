import sys


def main():
    data = sys.stdin.read().split()
    N, A, B = int(data[0]), int(data[1]), int(data[2])
    S = data[3:]
    g, y = B, A
    while y:
        g, y = y, g % y
    odd = (A // g + B // g) % 2 == 1

    def color(i, j):
        return (i // g + j // g) % 2 if odd else i // g % 2

    moves = sorted({(s * x, t * y) for x, y in ((A, B), (B, A)) for s in (1, -1) for t in (1, -1)})
    graph = [[] for _ in range(N * N)]
    left = []
    for i in range(N):
        for j in range(N):
            if S[i][j] == "." and color(i, j) == 0:
                v = i * N + j
                left.append(v)
                for x, y in moves:
                    p, q = i + x, j + y
                    if 0 <= p < N and 0 <= q < N and S[p][q] == ".":
                        graph[v].append(p * N + q)
    match = [-1] * (N * N)
    for v in left:  # まず、簡単に組めるものを組む
        for u in graph[v]:
            if match[u] < 0:
                match[u], match[v] = v, u
                break
    while True:
        # 幅優先探索で、左の頂点の深さを決める
        depth = [-1] * (N * N)
        queue = [v for v in left if match[v] < 0]
        for v in queue:
            depth[v] = 0
        found = False
        for v in queue:
            for u in graph[v]:
                w = match[u]
                if w < 0:
                    found = True
                elif depth[w] < 0:
                    depth[w] = depth[v] + 1
                    queue.append(w)
        if not found:
            break
        # 深さの順に進む増加道を、重ならないように見つける
        place = [0] * (N * N)
        for s in left:
            if match[s] >= 0:
                continue
            path = [s]
            while path:
                v = path[-1]
                if place[v] == len(graph[v]):
                    path.pop()
                    continue
                u = graph[v][place[v]]
                place[v] += 1
                w = match[u]
                if w < 0:
                    while path:  # 組を入れかえる
                        v = path.pop()
                        u, match[v] = match[v], u
                        match[graph[v][place[v] - 1]] = v
                    break
                if depth[w] == depth[v] + 1:
                    path.append(w)
    ans = [list(row) for row in S]
    reached = [False] * (N * N)  # 着いた右の頂点（queue は、着いた左の頂点）
    for v in queue:
        ans[v // N][v % N] = "o"
        for u in graph[v]:
            reached[u] = True
    for i in range(N):
        for j in range(N):
            if S[i][j] == "." and color(i, j) == 1 and not reached[i * N + j]:
                ans[i][j] = "o"
    print("\n".join(map("".join, ans)))


main()
