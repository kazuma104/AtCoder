import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    pairs = sorted((a - b, a) for a, b in zip(data[2::2], data[3::2]))
    ans = 0
    for d, a in pairs:
        if n >= a:
            k = (n - a) // d + 1
            ans += k
            n -= k * d
    print(ans)


main()
