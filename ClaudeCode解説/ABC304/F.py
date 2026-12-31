N = int(input())
S = input()
MOD = 998244353
divisors = [d for d in range(1, N) if N % d == 0]
exact = {}
for M in divisors:
    must = [False] * M
    for i in range(N):
        if S[i] == ".":
            must[i % M] = True
    ways = pow(2, must.count(False), MOD)
    for d in exact:
        if M % d == 0:
            ways -= exact[d]
    exact[M] = ways % MOD
print(sum(exact.values()) % MOD)
