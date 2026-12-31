import sys
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def find_factor(n):  # ポラードのロー法
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        x = y = 2
        product, count = 1, 0
        while True:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            if x == y:
                break
            product = product * (x - y) % n
            count += 1
            if product == 0:
                g = gcd(x - y, n)
                if g > 1:
                    return g
                break
            if count % 100 == 0:
                g = gcd(product, n)
                if g > 1:
                    return g
        g = gcd(product, n)
        if 1 < g < n:
            return g
        c += 1


def factorize(n):
    result = []
    stack = [n]
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        if is_prime(n):
            result.append(n)
        else:
            d = find_factor(n)
            stack += [d, n // d]
    return result


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    primes = factorize(M)
    powers = [p ** primes.count(p) for p in set(primes)]
    K = len(powers)
    sub = [0] * (1 << K)
    for a in data[2:]:
        if M % a == 0:
            s = 0
            for i, q in enumerate(powers):
                if a % q == 0:
                    s |= 1 << i
            sub[s] += 1
    for i in range(K):  # 部分集合の合計にする
        for s in range(1 << K):
            if s >> i & 1:
                sub[s] += sub[s ^ 1 << i]
    ans = 0
    for s in range(1 << K):
        sign = -1 if (K - bin(s).count("1")) % 2 else 1
        ans += sign * pow(2, sub[s], MOD)
    if M == 1:
        ans -= 1  # 1 つも選ばない場合
    print(ans % MOD)


main()
