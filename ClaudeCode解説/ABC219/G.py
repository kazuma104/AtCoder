import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    graph = [[] for _ in range(N + 1)]
    for i in range(3, 3 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    BORDER = 600
    large = [len(g) > BORDER for g in graph]
    near_large = [[to for to in g if large[to]] for g in graph]

    value = list(range(N + 1))  # 直接書かれた数
    when = [0] * (N + 1)  # それが何回目の操作か
    sent = [0] * (N + 1)  # 多い頂点が配った数
    sent_when = [0] * (N + 1)

    def update(v):
        # v の数を、一番新しいものにする
        for u in near_large[v]:
            if sent_when[u] > when[v]:
                when[v] = sent_when[u]
                value[v] = sent[u]

    for t, x in enumerate(data[3 + 2 * M:], 1):
        update(x)
        if large[x]:
            sent[x] = value[x]
            sent_when[x] = t
        else:
            new = value[x]
            for to in graph[x]:
                value[to] = new
                when[to] = t
    for v in range(1, N + 1):
        update(v)
    print(*value[1:])


main()
