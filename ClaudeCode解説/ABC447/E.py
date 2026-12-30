import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    count = N
    ans = 0
    for i in range(M, 0, -1):
        u, v = find(data[2 * i]), find(data[2 * i + 1])
        if u == v:
            continue
        if count > 2:
            parent[u] = v
            count -= 1
        else:
            ans += pow(2, i, MOD)
    print(ans % MOD)


main()
