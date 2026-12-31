import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, X = data[0], data[1]
    items = sorted(zip(data[2::2], data[3::2]))

    lines = [(0, 0)]  # (傾き, 切片)
    head = 0
    SC = SAC = 0
    dp = 0
    for a, c in items:
        SC += c
        SAC += a * c
        # 次の直線の方が小さい間、進む
        while head + 1 < len(lines) and \
                lines[head][0] * a + lines[head][1] >= lines[head + 1][0] * a + lines[head + 1][1]:
            head += 1
        m, b = lines[head]
        dp = X + a * SC - SAC + m * a + b
        # 新しい直線を加える
        m, b = -SC, dp + SAC
        while len(lines) - head >= 2:
            m1, b1 = lines[-2]
            m2, b2 = lines[-1]
            # 真ん中の直線が、最小になることがあるか
            if (b2 - b1) * (m1 - m) >= (b - b1) * (m1 - m2):
                lines.pop()
            else:
                break
        lines.append((m, b))
    print(dp)


main()
