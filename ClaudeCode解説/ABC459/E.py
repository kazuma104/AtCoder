import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = [0, 0] + data[1:N]
    rest = [0] + data[N:2 * N]  # 部分木に残っているアメ
    D = [0] + data[2 * N:3 * N]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, N + 1):
        graph[P[i]].append(i)
    order = [1]
    for v in order:
        order += graph[v]
    up = down = 1
    fact = [1] * (max(D) + 1)
    for i in range(1, len(fact)):
        fact[i] = fact[i - 1] * i % MOD
    for v in reversed(order):
        n, d = rest[v], D[v]
        if n < d:
            print(0)
            return
        for x in range(n - d + 1, n + 1):
            up = up * (x % MOD) % MOD
        down = down * fact[d] % MOD
        rest[P[v]] += n - d
    print(up * pow(down, -1, MOD) % MOD)


main()
