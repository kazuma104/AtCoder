import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N + 1)]
    pos = 3
    for _ in range(M):
        a, b = data[pos], data[pos + 1]
        pos += 2
        graph[a].append(b)
        graph[b].append(a)
    rest = [-1] * (N + 1)
    boxes = [[] for _ in range(N + 1)]  # 体力ごとの頂点
    for _ in range(K):
        p, h = data[pos], data[pos + 1]
        pos += 2
        rest[p] = h
        boxes[h].append(p)
    for h in range(N, 0, -1):
        for v in boxes[h]:
            if rest[v] != h:  # もっと良い体力で処理済み
                continue
            for u in graph[v]:
                if rest[u] < h - 1:
                    rest[u] = h - 1
                    boxes[h - 1].append(u)
    ans = [v for v in range(1, N + 1) if rest[v] >= 0]
    print(len(ans))
    print(*ans)


main()
