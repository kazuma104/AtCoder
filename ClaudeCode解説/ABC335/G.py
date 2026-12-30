import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, P = data[0], data[1]
    A = data[2:]
    # P - 1 を素因数分解する
    factors = []
    x = P - 1
    q = 2
    while q * q <= x:
        if x % q == 0:
            e = 0
            while x % q == 0:
                x //= q
                e += 1
            factors.append((q, e))
        q += 1
    if x > 1:
        factors.append((x, 1))
    K = len(factors)

    def order(a, l, r):  # 素因数 l 〜 r-1 についての位数
        if a == 1:
            return 1
        if r - l == 1:
            q = factors[l][0]
            d = 1
            while a != 1:
                a = pow(a, q, P)
                d *= q
            return d
        m = (l + r) // 2
        left = right = 1
        for q, e in factors[l:m]:
            left *= q**e
        for q, e in factors[m:r]:
            right *= q**e
        return order(pow(a, right, P), l, m) * order(pow(a, left, P), m, r)

    count = {}
    for a in A:
        d = order(a, 0, K) if K else 1
        count[d] = count.get(d, 0) + 1
    divisors = [1]
    for q, e in factors:
        divisors = [d * q**i for d in divisors for i in range(e + 1)]
    divisors.sort()
    total = {d: count.get(d, 0) for d in divisors}  # 約数全部の個数の合計にする
    for q, _ in factors:
        for d in divisors:
            if d % q == 0:
                total[d] += total[d // q]
    print(sum(c * total[d] for d, c in count.items()))


main()
