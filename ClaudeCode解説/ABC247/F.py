N = int(input())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
MOD = 998244353
f = [0, 1, 3]
for n in range(3, N + 1):
    f.append((f[-1] + f[-2]) % MOD)

to = dict(zip(P, Q))
seen = [False] * (N + 1)
ans = 1
for s in range(1, N + 1):
    length = 0
    v = s
    while not seen[v]:
        seen[v] = True
        length += 1
        v = to[v]
    if length > 0:
        ans = ans * f[length] % MOD
print(ans)
