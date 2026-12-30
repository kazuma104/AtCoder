N, K = map(int, input().split())
MOD = 10**9 + 7
f = [0] * (K + 1)
ans = 0
for g in range(K, 0, -1):
    f[g] = (pow(K // g, N, MOD) - sum(f[2 * g::g])) % MOD
    ans += g * f[g]
print(ans % MOD)
