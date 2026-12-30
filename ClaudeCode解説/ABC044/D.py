def digit_sum(b, n):
    total = 0
    while n > 0:
        total += n % b
        n //= b
    return total


def solve(n, s):
    if s > n:
        return -1
    if s == n:
        return n + 1
    # b が √n 以下
    b = 2
    while b * b <= n:
        if digit_sum(b, n) == s:
            return b
        b += 1
    # b が √n より大きい → 2桁。上の桁 p を大きい方から試す
    for p in range(b, 0, -1):
        if (n - s) % p == 0:
            base = (n - s) // p + 1
            if base >= 2 and digit_sum(base, n) == s:
                return base
    return -1


n = int(input())
s = int(input())
print(solve(n, s))
