from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
MOD = 998244353
MAX = 3001
dp = [1] + [0] * (MAX - 1)  # 最初は 0 から始まると考える
for a, b in zip(A, B):
    total = list(accumulate(dp))
    dp = [0] * MAX
    for v in range(a, b + 1):
        dp[v] = total[v] % MOD
print(sum(dp) % MOD)
