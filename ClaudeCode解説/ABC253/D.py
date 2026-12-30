from math import gcd

N, A, B = map(int, input().split())


def total(d):  # d の倍数の合計
    k = N // d
    return d * k * (k + 1) // 2


print(total(1) - total(A) - total(B) + total(A * B // gcd(A, B)))
