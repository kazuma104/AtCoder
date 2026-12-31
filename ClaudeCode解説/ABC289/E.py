import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    for _ in range(data[0]):
        N, M = data[pos], data[pos + 1]
        C = data[pos + 2:pos + 2 + N]
        pos += 2 + N
        # near[v][c] = v の隣で、色が c の頂点
        near = [([], []) for _ in range(N)]
        for _ in range(M):
            u, v = data[pos] - 1, data[pos + 1] - 1
            pos += 2
            near[u][C[v]].append(v)
            near[v][C[u]].append(u)
        dist = [-1] * (N * N)  # 組 (a, b) を a * N + b で表す
        start, goal = N - 1, (N - 1) * N
        dist[start] = 0
        queue = [start]
        for s in queue:
            a, b = divmod(s, N)
            d = dist[s] + 1
            for c in (0, 1):
                others = near[b][1 - c]
                for x in near[a][c]:
                    base = x * N
                    for y in others:
                        if dist[base + y] < 0:
                            dist[base + y] = d
                            queue.append(base + y)
            if dist[goal] >= 0:
                break
        print(dist[goal])


main()
