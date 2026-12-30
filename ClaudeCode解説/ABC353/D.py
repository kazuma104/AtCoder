N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
total = 0  # 左にある数の合計
ans = 0
for i, a in enumerate(A):
    ans += total * 10 ** len(str(a)) + i * a
    total = (total + a) % MOD
print(ans % MOD)
