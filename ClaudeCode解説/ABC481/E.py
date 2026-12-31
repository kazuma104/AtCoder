import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        stars = []
        c = 0  # 上側の個数
        for i in range(p + 1, p + 1 + 2 * N, 2):
            x, y = data[i], data[i + 1]
            side = 1
            if y < 0 or (y == 0 and x < 0):
                x, y, side = -x, -y, -1
            else:
                c += 1
            key = (x << 64) // y if y else 1 << 100
            stars.append((key, side))
        p += 1 + 2 * N
        stars.sort()
        best = max(c, N - c)
        for key, side in stars:
            c -= side
            best = max(best, c, N - c)
        out.append(best)
    print("\n".join(map(str, out)))


main()
