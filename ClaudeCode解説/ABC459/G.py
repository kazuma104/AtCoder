import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, 1 + 4 * data[0], 4):
        A, B, X, Y = data[i], data[i + 1], data[i + 2], data[i + 3]
        if B * B < 2 * A * B + A * A:  # B / A が 1 + √2 より小さい
            A, B, X, Y = B - A, A + B, X + Y, X - Y
        g, y = A, B
        while y:
            g, y = y, g % y
        if X % g or Y % g:
            out.append(-1)
            continue
        a, b, x, y = A // g, B // g, X // g, Y // g
        inverse = pow(a, -1, b) if b > 1 else 0
        p0 = x * inverse % b
        q0 = (x - a * p0) // b
        s0 = y * inverse % b
        r0 = (y - a * s0) // b
        # p = p0 + b k, q = q0 - a k, s = s0 + b l, r = r0 - a l
        # 小数での最小の点の候補
        low = 1e30
        n = a * a + b * b
        m = b * b - a * a
        points = [(-p0 / b, r0 / a), (q0 / a, -s0 / b)]
        for e in (1, -1):  # p = e r
            for f in (1, -1):  # q = f s
                # b k + e a l = e r0 - p0,  -a k - f b l = f s0 - q0
                c, d = e * r0 - p0, f * s0 - q0
                det = -f * b * b + e * a * a
                points.append(((-f * b * c - e * a * d) / det, (b * d + a * c) / det))
        for k, l in points:
            t = max(abs(p0 + b * k), abs(r0 - a * l)) + max(abs(q0 - a * k), abs(s0 + b * l))
            if t < low:
                low, bk, bl = t, k, l
        k0, l0 = round(bk), round(bl)
        best = 1 << 60
        for k in range(k0 - 3, k0 + 4):
            p, q = p0 + b * k, q0 - a * k
            for l in range(l0 - 3, l0 + 4):
                r, s = r0 - a * l, s0 + b * l
                if (p ^ r) & 1 == 0 and (q ^ s) & 1 == 0:
                    t = max(abs(p), abs(r)) + max(abs(q), abs(s))
                    if t < best:
                        best = t
        out.append(best if best < 1 << 60 else -1)
    print("\n".join(map(str, out)))


main()
