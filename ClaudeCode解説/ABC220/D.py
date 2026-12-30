N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
dp = [0] * 10
dp[A[0]] = 1
for a in A[1:]:
    new = [0] * 10
    for k in range(10):
        new[(k + a) % 10] += dp[k]
        new[k * a % 10] += dp[k]
    dp = [x % MOD for x in new]
for x in dp:
    print(x)
