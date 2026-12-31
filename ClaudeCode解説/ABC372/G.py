import sys


def floor_sum(n, m, a, b):  # Σ_{i=0}^{n-1} (a i + b) // m
    total = 0
    while True:
        total += (a // m) * (n * (n - 1) // 2) + (b // m) * n
        a %= m
        b %= m
        last = a * n + b
        if last < m:
            return total
        n, b = last // m, last % m
        m, a = a, m


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        lines = []
        end = 1 << 60
        for i in range(p + 1, p + 1 + 3 * N, 3):
            a, b, c = data[i], data[i + 1], data[i + 2] - 1
            end = min(end, (c - b) // a)
            # 傾き a / b の順に並べるための整数（違う傾きなら、必ず違う値になる）
            lines.append(((a << 62) // b, a, b, c))
        p += 1 + 3 * N
        if end < 1:
            out.append(0)
            continue
        lines.sort()
        hull = []  # (a, b, c, どの x から一番低いか)
        for key, a, b, c in lines:
            start = 1
            while hull:
                a2, b2, c2, s2 = hull[-1]
                d = a * b2 - a2 * b  # 傾きの差（0 以上）
                e = c * b2 - c2 * b
                # (c - a x) / b <= (c2 - a2 x) / b2 となる最小の x
                if d == 0:
                    start = s2 if e < 0 else 1 << 60
                else:
                    start = max(1, -(-e // d))
                if start <= s2:
                    hull.pop()
                    start = 1
                else:
                    break
            if start <= end:
                hull.append((a, b, c, start))
        total = 0
        for k, (a, b, c, l) in enumerate(hull):
            r = hull[k + 1][3] - 1 if k + 1 < len(hull) else end
            if l <= r:
                total += floor_sum(r - l + 1, b, a, c - a * r)
        out.append(total)
    print("\n".join(map(str, out)))


main()
