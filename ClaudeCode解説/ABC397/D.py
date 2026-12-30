from math import isqrt


def solve(N):
    d = 1
    while d * d * d < N:
        if N % d == 0:
            inside = 12 * (N // d) - 3 * d * d
            r = isqrt(inside)
            if r * r == inside and r > 3 * d and (r - 3 * d) % 6 == 0:
                y = (r - 3 * d) // 6
                return y + d, y
        d += 1
    return (-1,)


print(*solve(int(input())))
