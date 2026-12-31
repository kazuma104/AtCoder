import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    W = 81650
    keys = []
    for i in range(N):
        x, y = data[1 + 2 * i], data[2 + 2 * i]
        strip = x // W
        keys.append((strip, y if strip % 2 == 0 else -y, i + 1))
    keys.sort()
    order = [i for strip, y, i in keys]
    k = order.index(1)
    print(*order[k:], *order[:k])


main()
