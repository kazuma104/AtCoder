H, W, A, B = map(int, input().split())
MOD = 10**9 + 7

# 階乗と、その逆元
size = H + W
fact = [1] * (size + 1)
for i in range(1, size + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (size + 1)
inv[size] = pow(fact[size], MOD - 2, MOD)
for i in range(size, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(n, k):
    return fact[n] * inv[k] % MOD * inv[n - k] % MOD


ans = 0
for j in range(B, W):  # 列 j で、下の A 行へ下りる
    ans += comb(H - A - 1 + j, j) * comb(A - 1 + W - 1 - j, A - 1)
print(ans % MOD)
