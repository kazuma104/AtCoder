N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
inv = pow(N, MOD - 2, MOD)
total = 1  # 今まで続いている確率の合計（x = 0 を含む）
ans = 0
for a in A:
    p = total * inv % MOD
    ans += p * a
    total += p
print(ans % MOD)
