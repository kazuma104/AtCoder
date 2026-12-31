P = int(input())
MOD = 998244353


def part(p, e):
    # p^0 〜 p^e についての d × φ(d) の合計
    total = 1
    for k in range(1, e + 1):
        total += p**k * (p**k - p**(k - 1))
    return total % MOD


n = P - 1
ans = 1
p = 2
while p * p <= n:
    if n % p == 0:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        ans = ans * part(p, e) % MOD
    p += 1
if n > 1:
    ans = ans * part(n, 1) % MOD
print((ans + 1) % MOD)
