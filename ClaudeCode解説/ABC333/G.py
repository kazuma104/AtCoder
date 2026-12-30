from fractions import Fraction


def main():
    r = Fraction(input())
    N = int(input())
    R, D = r.numerator, r.denominator
    if D <= N:
        print(R, D)
        return
    a, b, c, d = 0, 1, 1, 1  # a/b < r < c/d
    while True:
        moved = False
        # 左を進める
        k = min((R * b - a * D) // (c * D - R * d), (N - b) // d)
        if k > 0:
            a, b = a + k * c, b + k * d
            moved = True
        # 右を進める
        k = min((c * D - R * d) // (R * b - a * D), (N - d) // b)
        if k > 0:
            c, d = c + k * a, d + k * b
            moved = True
        if not moved:
            break
    if r - Fraction(a, b) <= Fraction(c, d) - r:
        print(a, b)
    else:
        print(c, d)


main()
