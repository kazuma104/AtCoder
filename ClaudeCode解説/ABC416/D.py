import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        A = sorted(data[p + 2:p + 2 + N])
        B = sorted(data[p + 2 + N:p + 2 + 2 * N], reverse=True)
        p += 2 + 2 * N
        total = sum(A) + sum(B)
        j = 0  # 次に使う A
        for b in B:
            while j < N and A[j] + b < M:
                j += 1
            if j == N:
                break
            total -= M
            j += 1
        print(total)


main()
