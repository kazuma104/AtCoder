N, M = map(int, input().split())
MOD = 10**9 + 7


def comb(n, r):
    top = bottom = 1
    for i in range(r):
        top = top * (n - i) % MOD
        bottom = bottom * (i + 1) % MOD
    return top * pow(bottom, MOD - 2, MOD) % MOD


ans = 1
p = 2
while p * p <= M:
    e = 0
    while M % p == 0:
        M //= p
        e += 1
    ans = ans * comb(e + N - 1, e) % MOD
    p += 1
if M > 1:  # 残った素数は1個だけ
    ans = ans * N % MOD
print(ans)
