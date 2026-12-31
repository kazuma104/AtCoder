import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, len(data), 3):
        x, y, k = data[i], data[i + 1], data[i + 2]
        count = 0
        while x != y:
            if x > y:
                x //= k
            else:
                y //= k
            count += 1
        out.append(count)
    print("\n".join(map(str, out)))


main()
