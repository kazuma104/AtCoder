import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, 1 + 4 * data[0], 4):
        a, b, x, y = data[i], data[i + 1], abs(data[i + 2]), abs(data[i + 3])
        if a > b:
            a, b, x, y = b, a, y, x
        best = 1 << 62
        half = abs(x - y) // 2  # 回数がそろうまでに加える往復の回数
        for k in (0, half - 1, half, half + 1):
            if k < 0:
                continue
            u, w = (x + 2 * k, y) if x < y else (x, y + 2 * k)
            n = u + w
            odd = (n + 1) // 2
            t = min(u, odd)  # 奇数回目に横へ動く回数
            cheap = t + (n - odd) - (u - t)
            cost = a * cheap + b * (n - cheap)
            if cost < best:
                best = cost
        out.append(best)
    print("\n".join(map(str, out)))


main()
