K = int(input())
N = len(input())
MOD = 10**9 + 7

# 逆元 1/1, 1/2, ..., 1/K
inv = [0, 1]
for j in range(2, K + 1):
    inv.append(MOD - (MOD // j) * inv[MOD % j] % MOD)

ans = 0
term = 1  # C(N-1+j, N-1) × 25^j
for j in range(K + 1):  # j = K - i
    if j > 0:
        term = term * (N - 1 + j) % MOD * inv[j] % MOD * 25 % MOD
    ans = (ans * 26 + term) % MOD  # 後ろの文字が増えるたびに 26 倍
print(ans)
