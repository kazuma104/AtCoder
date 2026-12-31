import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        line = deque()  # (増え方 - plus, 個数)
        plus = 0
        zero = 0
        for i in range(p + 3 * N - 2, p, -3):
            a, b, c = data[i], data[i + 1], data[i + 2]
            # 1. C より大きい増え方を、全部 C にする（後ろは無限に続く）
            while line and line[-1][0] + plus >= c:
                line.pop()
            line.append((c - plus, 1 << 60))
            # 2. 全部に B を足す
            plus += b
            # 3. 前から、合計 A の分を 0 にする
            zero = 0
            while True:
                m, n = line.popleft()
                m += plus
                k = min(n, a // m)
                zero += k
                a -= k * m
                if k < n:
                    if n - k > 1:
                        line.appendleft((m - plus, n - k - 1))
                    line.appendleft((m - a - plus, 1))
                    break
            if zero:
                line.appendleft((-plus, zero))
        out.append(zero)
        p += 1 + 3 * N
    print("\n".join(map(str, out)))


main()
