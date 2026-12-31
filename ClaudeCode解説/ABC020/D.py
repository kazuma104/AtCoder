N, K = map(int, input().split())
MOD = 10**9 + 7

# K の素因数
primes = []
x = K
p = 2
while p * p <= x:
    if x % p == 0:
        primes.append(p)
        while x % p == 0:
            x //= p
    p += 1
if x > 1:
    primes.append(x)

# K の約数
divisors = []
p = 1
while p * p <= K:
    if K % p == 0:
        divisors.append(p)
        if p * p != K:
            divisors.append(K // p)
    p += 1


def coprime_sum(n, m):
    # 1~n のうち、m と互いに素な数の合計
    terms = [1]  # 包除原理で使う数。符号つき
    for q in primes:
        if m % q == 0:
            terms += [-t * q for t in terms]
    total = 0
    for t in terms:
        c = n // abs(t)
        total += t * c * (c + 1) // 2
    return total


ans = 0
for d in divisors:
    ans += coprime_sum(N // d, K // d)
print(ans * K % MOD)
