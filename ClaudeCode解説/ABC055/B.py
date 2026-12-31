N = int(input())
MOD = 10**9 + 7
p = 1
for i in range(1, N + 1):
    p = p * i % MOD
print(p)
