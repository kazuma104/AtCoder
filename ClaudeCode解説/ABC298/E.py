N, A, B, P, Q = map(int, input().split())
MOD = 998244353
inv_p = pow(P, MOD - 2, MOD)
inv_q = pow(Q, MOD - 2, MOD)
first = [[0] * (N + 1) for _ in range(N + 1)]
second = [[0] * (N + 1) for _ in range(N + 1)]
for b in range(N):
    first[N][b] = second[N][b] = 1
for a in range(N - 1, 0, -1):
    for b in range(N - 1, 0, -1):
        first[a][b] = sum(second[min(a + i, N)][b] for i in range(1, P + 1)) * inv_p % MOD
        second[a][b] = sum(first[a][min(b + i, N)] for i in range(1, Q + 1)) * inv_q % MOD
print(first[A][B])
