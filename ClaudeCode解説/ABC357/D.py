N = int(input())
MOD = 998244353
r = pow(10, len(str(N)), MOD)
total = (pow(r, N, MOD) - 1) * pow(r - 1, -1, MOD)
print(N * total % MOD)
