import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    total = [0] * N
    for i in range(1, N):
        total[i] = total[i - 1]
        if i % 2 == 0:  # A[i-1] に寝て、A[i] に起きた
            total[i] += A[i] - A[i - 1]

    def f(t):
        i = bisect_right(A, t) - 1
        if i % 2 == 1:  # 寝ている途中
            return total[i] + t - A[i]
        return total[i]

    q = data[N + 2:]
    print("\n".join(str(f(r) - f(l)) for l, r in zip(q[::2], q[1::2])))


main()
