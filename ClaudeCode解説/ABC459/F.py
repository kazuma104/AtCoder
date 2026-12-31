import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        xs, ys = [0], [0]  # 下側の凸包
        s = 0
        ans = 0
        for i in range(1, N + 1):
            s += data[p + i] - i
            ans += s
            while len(xs) >= 2:
                x1, y1, x2, y2 = xs[-2], ys[-2], xs[-1], ys[-1]
                if (y2 - y1) * (i - x2) >= (s - y2) * (x2 - x1):
                    xs.pop()
                    ys.pop()
                else:
                    break
            xs.append(i)
            ys.append(s)
        p += 1 + N
        for j in range(1, len(xs)):
            L = xs[j] - xs[j - 1]
            q, r = divmod(ys[j] - ys[j - 1], L)
            ans -= ys[j - 1] * L + q * (L * (L + 1) // 2) + r * (r + 1) // 2
        out.append(ans)
    print("\n".join(map(str, out)))


main()
