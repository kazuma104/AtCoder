MOD = 998244353
X = list(map(int, input().split()))
fact = [1]
for i in range(1, sum(X) + 2):
    fact.append(fact[-1] * i % MOD)


def determinant(A):
    n = len(A)
    A = [[x % MOD for x in row] for row in A]
    det = 1
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c]), -1)
        if p < 0:
            return 0
        if p != c:
            A[p], A[c] = A[c], A[p]
            det = -det
        det = det * A[c][c] % MOD
        inv = pow(A[c][c], MOD - 2, MOD)
        for r in range(c + 1, n):
            f = A[r][c] * inv % MOD
            for k in range(c, n):
                A[r][k] = (A[r][k] - f * A[c][k]) % MOD
    return det


edges = [[0] * 8 for _ in range(8)]
for e in range(16):  # 4 桁の 2 進数 ijkl : ijk -> jkl
    edges[e >> 1][e & 7] += X[e]


def count(s, t):  # s から始まり t で終わる一筆書き
    g = [row[:] for row in edges]
    g[t][s] += 1  # 終点から始点への矢印を足す
    out = [sum(row) for row in g]
    if any(out[v] != sum(g[u][v] for u in range(8)) for v in range(8)):
        return 0
    used = [v for v in range(8) if out[v] > 0]
    others = [v for v in used if v != s]
    # s に向かう全域木の個数
    L = [[(out[v] if u == v else 0) - g[v][u] for u in others] for v in others]
    ways = determinant(L)
    for v in used:
        ways = ways * fact[out[v] - 1] % MOD
    return ways


ans = sum(count(s, t) for s in range(8) for t in range(8))
for x in X:
    ans = ans * pow(fact[x], MOD - 2, MOD) % MOD
print(ans)
