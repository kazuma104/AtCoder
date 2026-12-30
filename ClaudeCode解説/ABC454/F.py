import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        p += 2 + N
        b = [0] + [A[N - 1 - i] - A[i] for i in range(N // 2)] + [0]
        e = sorted((y - x) % M for x, y in zip(b, b[1:]))
        k = sum(e) // M
        print(sum(e[:len(e) - k]))


main()
