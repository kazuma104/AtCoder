MOD = 998244353
N = int(input())
D = [0] + list(map(int, input().split()))
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
value = [0] * (N + 1)  # value[j] = j で作られた状態の個数（1 位ごと）を (m-2)! で割ったもの
value[N - 1] = 1
first = N - 1  # 残っている状態は、first 以下の j で作られたもの
total = 2
for i in range(N - 2, 0, -1):
    m = N - i + 1
    a = i + D[i]
    c = 0
    if i < a <= first:
        c += value[a]
    j = a - D[i + 1]
    if i < j <= first:
        c += value[j]
    c = c * fact[m - 3] % MOD
    if D[i] != D[i + 1]:
        first = i
        total = 0
    value[i] = c * inv[m - 2] % MOD
    total += 2 * value[i]
print(total * fact[N - 2] % MOD)
