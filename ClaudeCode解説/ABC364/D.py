import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = sorted(data[2:2 + N])
    out = []
    for q in range(2 + N, 2 + N + 2 * Q, 2):
        b, k = data[q], data[q + 1]
        low, high = 0, N - k
        while low < high:
            m = (low + high) // 2
            if b - A[m] > A[m + k] - b:
                low = m + 1
            else:
                high = m
        out.append(max(abs(b - A[low]), abs(b - A[low + k - 1])))
    print("\n".join(map(str, out)))


main()
