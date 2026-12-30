import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        R = data[p + 1:p + 1 + N]
        p += 1 + N
        before = sum(R)
        for i in range(1, N):
            if R[i] > R[i - 1] + 1:
                R[i] = R[i - 1] + 1
        for i in range(N - 2, -1, -1):
            if R[i] > R[i + 1] + 1:
                R[i] = R[i + 1] + 1
        print(before - sum(R))


main()
