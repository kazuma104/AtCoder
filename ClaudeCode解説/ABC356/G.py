import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    points = sorted(zip(data[1:1 + 2 * N:2], data[2:2 + 2 * N:2]))
    hull = []  # 上側の凸包
    for a, b in points:
        if hull and hull[-1][1] >= b:  # 体力を多く使うのに、速くない
            continue
        if hull and hull[-1][0] == a:
            hull.pop()
        while len(hull) >= 2:
            (a1, b1), (a2, b2) = hull[-2], hull[-1]
            if (b2 - b1) * (a - a2) <= (b - b2) * (a2 - a1):
                hull.pop()
            else:
                break
        hull.append((a, b))
    # B/A が最大の点より左を取り除く
    s = 0
    while s + 1 < len(hull) and hull[s + 1][1] * hull[s][0] >= hull[s][1] * hull[s + 1][0]:
        s += 1
    hull = hull[s:]
    Q = data[1 + 2 * N]
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 2 * Q, 2):
        C, D = data[q], data[q + 1]
        a, b = hull[0]
        if b * C < D * a:
            out.append("-1")
            continue
        low, high = 0, len(hull)  # low 番目は B/A >= D/C
        while high - low > 1:
            m = (low + high) // 2
            a, b = hull[m]
            if b * C >= D * a:
                low = m
            else:
                high = m
        a1, b1 = hull[low]
        if high == len(hull):
            T = D / b1
        else:
            a2, b2 = hull[high]
            T = (C * (b2 - b1) - D * (a2 - a1)) / (a1 * b2 - a2 * b1)
        out.append(f"{T:.15f}")
    print("\n".join(out))


main()
