import sys


def main():
    data = sys.stdin.read().split()
    D = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
    INF = 10**18
    out = []
    for t in range(int(data[0])):
        A, B, s = data[1 + 3 * t:4 + 3 * t]
        A, B = int(A), int(B)
        use = [D[i] for i in range(8) if s[i] == "1"]
        best = INF if (A, B) != (0, 0) else 0
        for ex, ey, first in [(0, 0, 0)] + [(x, y, 1) for x, y in use]:
            a, b = A - ex, B - ey  # 余りの 1 手を使った後の目標
            if a == 0 and b == 0:
                best = min(best, first)
                continue
            for i in range(len(use)):
                ux, uy = use[i]
                if a * uy == b * ux and a * ux + b * uy > 0:  # 1 方向だけ
                    best = min(best, first + max(abs(a), abs(b)))
                for j in range(i):
                    vx, vy = use[j]
                    det = ux * vy - uy * vx
                    if det == 0:
                        continue
                    p = a * vy - b * vx
                    q = ux * b - uy * a
                    if p % det == 0 and q % det == 0:
                        p //= det
                        q //= det
                        if p >= 0 and q >= 0 and first + p + q < best:
                            best = first + p + q
        out.append(best if best < INF else -1)
    print("\n".join(map(str, out)))


main()
