import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    count = [0] * N
    for a, b in zip(data[2::2], data[3::2]):
        count[(a + b) % N] += 1
    print(M * (M - 1) // 2 - sum(c * (c - 1) // 2 for c in count))


main()
