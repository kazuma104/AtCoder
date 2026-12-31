import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n = 1 << data[p]
        blocks = [[x] for x in data[p + 1:p + 1 + n]]
        p += 1 + n
        while len(blocks) > 1:
            blocks = [
                a + b if a[0] < b[0] else b + a
                for a, b in zip(blocks[::2], blocks[1::2])
            ]
        print(*blocks[0])


main()
