import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MOD = 998244353
    inv = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
    parent = list(range(2 * N))  # 木での親（根は自分）
    top = list(range(2 * N))  # UnionFind
    size = [1] * (2 * N)
    value = [0] * (2 * N)

    def find(v):
        while top[v] != v:
            top[v] = top[top[v]]
            v = top[v]
        return v

    for i in range(N - 1):
        p, q = find(data[1 + 2 * i] - 1), find(data[2 + 2 * i] - 1)
        new = N + i
        a, b = size[p], size[q]
        value[p] = a * inv[a + b] % MOD
        value[q] = b * inv[a + b] % MOD
        size[new] = a + b
        parent[p] = parent[q] = top[p] = top[q] = new
    for v in range(2 * N - 3, -1, -1):  # 番号の大きい頂点ほど上にある
        value[v] = (value[v] + value[parent[v]]) % MOD
    print(*value[:N])


main()
