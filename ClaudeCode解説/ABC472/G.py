import sys


def main():
    data = sys.stdin.read().split()
    H, W = int(data[0]), int(data[1])
    S = data[2:]
    number = [[-1] * W for _ in range(H)]  # 横の列の番号
    gain = []
    for i in range(H):
        for j in range(W):
            if S[i][j] == "#":
                continue
            if j == 0 or S[i][j - 1] == "#":
                gain.append(0)
            number[i][j] = len(gain) - 1
            gain[-1] += 1 if S[i][j] == "-" else -1
    n = len(gain)
    s, t = n, n + 1
    INF = 10**9
    graph = [{} for _ in range(n + 2)]  # graph[a][b] = 残りの容量
    for v, w in enumerate(gain):
        if w > 0:
            graph[s][v] = w
            graph[v][s] = 0
        elif w < 0:
            graph[v][t] = -w
            graph[t][v] = 0
    for i in range(H - 1):
        for j in range(W):
            a, b = number[i][j], number[i + 1][j]
            if a >= 0 and b >= 0:
                graph[a][b] = INF
                graph[b].setdefault(a, 0)
    flow = 0
    while True:
        before = {s: -1}
        queue = [s]
        for v in queue:
            for u, c in graph[v].items():
                if c > 0 and u not in before:
                    before[u] = v
                    queue.append(u)
            if t in before:
                break
        if t not in before:
            break
        path = []
        v = t
        while v != s:
            path.append((before[v], v))
            v = before[v]
        f = min(graph[a][b] for a, b in path)
        for a, b in path:
            graph[a][b] -= f
            graph[b][a] += f
        flow += f
    print(-sum(gain) + sum(w for w in gain if w > 0) - flow)


main()
