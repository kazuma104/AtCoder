import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    for _ in range(data[0]):
        N = data[pos]
        pos += 2
        a = b = 0
        best = -10**30
        for _ in range(N):
            x, y = data[pos], data[pos + 1]
            pos += 2
            points = [1, y]
            if x < 0 and b > 0:
                points.append(max(1, min(y, b // -x)))  # B が 0 以上の最後
            for t in points:
                best = max(best, a + b * t + x * t * (t + 1) // 2)
            a += b * y + x * y * (y + 1) // 2
            b += x * y
        print(best)


main()
