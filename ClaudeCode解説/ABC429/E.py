import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, M = int(data[0]), int(data[1])
    graph = [[] for _ in range(N)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = int(data[i]) - 1, int(data[i + 1]) - 1
        graph[u].append(v)
        graph[v].append(u)
    S = data[2 + 2 * M]
    first = [-1] * N  # 最初に来た出発点
    second = [-1] * N
    total = [0] * N  # 2 つの距離の合計
    now = []
    for v in range(N):
        if S[v] == 83:  # "S"
            first[v] = v
            now.append((v, v))
    d = 0
    while now:
        d += 1
        after = []
        for v, s in now:
            for u in graph[v]:
                if first[u] < 0:
                    first[u] = s
                elif second[u] < 0 and first[u] != s:
                    second[u] = s
                else:
                    continue
                total[u] += d
                after.append((u, s))
        now = after
    print("\n".join([str(total[v]) for v in range(N) if S[v] == 68]))


main()
