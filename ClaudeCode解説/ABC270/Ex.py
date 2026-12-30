N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
inv_n = pow(N, MOD - 2, MOD)
total = 0
q = 1
for i in range(1, N):
    length = A[i] - A[i - 1]
    if length == 0:
        continue
    r = i * inv_n % MOD  # この間の比
    end = pow(r, length, MOD)
    # q × (1 + r + … + r^(length-1))
    total += q * (1 - end) % MOD * pow(1 - r, MOD - 2, MOD) % MOD
    q = q * end % MOD
print(total * pow(q, MOD - 2, MOD) % MOD)
