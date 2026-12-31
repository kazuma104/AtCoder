A = int(input())
B = int(input())
C = int(input())
MOD = 10**9 + 7

bottom = (A * B + A * C - B * C) % MOD
inverse = pow(bottom, MOD - 2, MOD)  # 分母で割る代わりに掛ける数
r = (B * C - A * C) * inverse % MOD
c = (B * C - A * B) * inverse % MOD
print(r, c)
