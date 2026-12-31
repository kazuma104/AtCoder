import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    near = [{} for _ in range(N + 1)]  # 辺の番号 -> 相手
    length = [1] * M
    for i in range(M):
        u, v = data[2 + 2 * i], data[3 + 2 * i]
        near[u][i] = v
        near[v][i] = u
    # 次数 1 の頂点を取り除く
    stack = [v for v in range(2, N) if len(near[v]) == 1]
    while stack:
        v = stack.pop()
        if len(near[v]) != 1:
            continue
        i, u = near[v].popitem()
        del near[u][i]
        if len(near[u]) == 1 and 1 < u < N:
            stack.append(u)
    # 次数 2 の頂点をまとめる
    for v in range(2, N):
        if len(near[v]) == 2:
            (i, a), (j, b) = near[v].items()
            if i == j or a == v or b == v:
                continue
            near[v] = {}
            del near[a][i]
            del near[b][j]
            if a != b:  # a = b なら、もどってくるだけの輪なので、使わない
                length[i] += length[j]
                near[a][i] = b
                near[b][i] = a
    names = [v for v in range(1, N + 1) if near[v] or v == 1 or v == N]
    number = {v: k for k, v in enumerate(names)}
    graph = [[(number[u], length[i]) for i, u in near[v].items()] for v in names]
    goal = number[N]
    ans = [0] * N
    seen = [False] * len(names)

    def dfs(v, d):
        if v == goal:
            ans[d] += 1
            return
        seen[v] = True
        for u, w in graph[v]:
            if not seen[u]:
                dfs(u, d + w)
        seen[v] = False

    dfs(0, 0)
    print(*ans[1:])


main()
