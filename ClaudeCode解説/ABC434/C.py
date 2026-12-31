import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, H = data[p], data[p + 1]
        low = high = H
        now = 0
        ok = True
        for i in range(p + 2, p + 2 + 3 * N, 3):
            t, l, u = data[i], data[i + 1], data[i + 2]
            low = max(low - (t - now), l)
            high = min(high + (t - now), u)
            now = t
            if low > high:
                ok = False
                break
        p += 2 + 3 * N
        print("Yes" if ok else "No")


main()
