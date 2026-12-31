import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[1:2 + N]  # A[1] 〜 A[N]
    small = sorted(range(1, N + 1), key=A.__getitem__)[:6]
    p = 2 + N
    out = []
    for _ in range(Q):
        k = data[p]
        removed = data[p + 1:p + 1 + k]
        p += 1 + k
        for i in small:
            if i not in removed:
                out.append(A[i])
                break
    print("\n".join(map(str, out)))


main()
