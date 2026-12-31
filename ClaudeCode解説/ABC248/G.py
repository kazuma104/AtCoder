import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    MOD = 998244353
    graph = [[] for _ in range(N)]
    for i in range(N + 1, N + 1 + 2 * (N - 1), 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)

    # 根から近い順に番号を付け直す
    number = [-1] * N
    number[0] = 0
    order = [0]
    parent = [N] * N  # 新しい番号での親（根の親は N）
    for v in order:
        for to in graph[v]:
            if number[to] < 0:
                number[to] = len(order)
                parent[number[to]] = number[v]
                order.append(to)
    value = [A[v] for v in order] + [1]
    MAX = max(A)
    group = [[] for _ in range(MAX + 1)]  # 値ごとの頂点
    for v in range(N):
        group[value[v]].append(v)

    phi = list(range(MAX + 1))
    for p in range(2, MAX + 1):
        if phi[p] == p:
            for q in range(p, MAX + 1, p):
                phi[q] -= phi[q] // p

    count = [1] * (N + 1)
    length = [1] * (N + 1)
    ans = 0
    for d in range(1, MAX + 1):
        vertices = []
        for m in range(d, MAX + 1, d):
            if group[m]:
                vertices += group[m]
        if len(vertices) < 2:
            continue
        vertices.sort(reverse=True)
        total = 0
        for v in vertices:
            c, s = count[v], length[v]
            count[v] = length[v] = 1  # 次の d のために元にもどす
            p = parent[v]
            if p < N and value[p] % d == 0:
                total += length[p] * c + s * count[p]
                count[p] += c
                length[p] += s + c
        ans += total % MOD * phi[d]
    print(ans % MOD)


main()
