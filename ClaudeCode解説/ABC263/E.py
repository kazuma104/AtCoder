N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
total = [0] * (N + 1)  # total[i] = f[i] + f[i+1] + … + f[N-1]（0 から数える）
f = 0
for i in range(N - 2, -1, -1):
    a = A[i]
    s = total[i + 1] - total[i + a + 1]
    f = (a + 1 + s) * pow(a, MOD - 2, MOD) % MOD
    total[i] = (total[i + 1] + f) % MOD
print(f)
