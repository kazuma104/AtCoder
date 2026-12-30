N, K = map(int, input().split())
A = sorted(map(int, input().split()))
MOD = 10**9 + 7

# choose[i] = C(i, K-1)
choose = [0] * N
if K - 1 < N:
    choose[K - 1] = 1
for i in range(K, N):
    choose[i] = choose[i - 1] * i % MOD * pow(i - K + 1, MOD - 2, MOD) % MOD

ans = 0
for i, a in enumerate(A):
    ans += a * (choose[i] - choose[N - 1 - i])
print(ans % MOD)
