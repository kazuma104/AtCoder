W, H = map(int, input().split())
MOD = 10**9 + 7

n, k = W + H - 2, W - 1
top = bottom = 1
for i in range(1, k + 1):
    top = top * (n - k + i) % MOD
    bottom = bottom * i % MOD
print(top * pow(bottom, MOD - 2, MOD) % MOD)
