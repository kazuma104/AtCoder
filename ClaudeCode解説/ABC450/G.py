MOD = 998244353
N = int(input())
A = list(map(int, input().split()))
e = 0
for n in range(2, N + 1):
    e = ((n - 2) * (n - 3) // 2 * e - 1) * pow(n * (n - 1) // 2, -1, MOD) % MOD
square = sum(a * a for a in A)
print((square + e * (sum(A) ** 2 - square)) % MOD)
