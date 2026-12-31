N, X, Y = input().split()
N, X, Y = int(N), int(X), int(Y)
C = input()
MOD = 998244353
inv100 = pow(100, MOD - 2, MOD)
p = [(X if c == "T" else Y) * inv100 % MOD for c in C]
z = 1  # 1 日に 1 回もアクセスがない確率
for x in p:
    z = z * (1 - x) % MOD
loop = pow(1 - z, MOD - 2, MOD)
P = [[0] * 24 for _ in range(24)]
for i in range(24):
    none = loop
    for k in range(1, 25):
        j = (i + k) % 24
        P[i][j] = none * p[j] % MOD
        none = none * (1 - p[j]) % MOD

now = [0] * 24
now[23] = 1
while N > 0:
    if N & 1:
        now = [sum(now[i] * P[i][j] for i in range(24)) % MOD for j in range(24)]
    columns = list(zip(*P))
    P = [[sum(a * b for a, b in zip(row, col)) % MOD for col in columns] for row in P]
    N >>= 1
print(sum(now[j] for j in range(24) if C[j] == "A") % MOD)
