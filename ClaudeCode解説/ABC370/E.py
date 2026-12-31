N, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353
by_sum = {0: 1}  # 累積和 -> dp の合計
total = 1  # dp の合計
p = 0
for a in A:
    p += a
    x = (total - by_sum.get(p - K, 0)) % MOD
    by_sum[p] = (by_sum.get(p, 0) + x) % MOD
    total = (total + x) % MOD
print(x)
