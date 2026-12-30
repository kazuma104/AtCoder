MOD = 998244353
N = int(input())
S = input()
if S[0] == "x" or S[-1] == "x":
    print(0)
else:
    fact = [1] * (N + 2)
    for i in range(1, N + 2):
        fact[i] = fact[i - 1] * i % MOD
    f = [0] * (N + 1)
    for d in range(1, N):
        f[d] = (fact[d + 1] - sum(f[j] * fact[d - j + 1] for j in range(1, d))) % MOD
    ans = 1
    before = 0
    for k in range(1, N):
        if S[k] == "o":
            ans = ans * f[k - before] % MOD
            before = k
    print(ans)
