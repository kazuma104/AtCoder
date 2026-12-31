N, M = map(int, input().split())
MOD = 10**9 + 7

fact = [1] * (M + 1)
for i in range(1, M + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (M + 1)
inv[M] = pow(fact[M], MOD - 2, MOD)
for i in range(M, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

total = 0
for k in range(N + 1):
    comb = fact[N] * inv[k] % MOD * inv[N - k] % MOD
    # P(M-k, N-k) = (M-k)! ÷ (M-N)!
    term = comb * fact[M - k] % MOD * inv[M - N] % MOD
    total += -term if k % 2 == 1 else term
print(total * fact[M] % MOD * inv[M - N] % MOD)
