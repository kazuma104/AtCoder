n = int(input())
k = int(input())
MOD = 10**9 + 7

# C(n + k - 1, k) = 上 / 下
top = 1
bottom = 1
for i in range(1, k + 1):
    top = top * (n - 1 + i) % MOD
    bottom = bottom * i % MOD

# bottom で割る代わりに、bottom の (MOD-2) 乗を掛ける
print(top * pow(bottom, MOD - 2, MOD) % MOD)
