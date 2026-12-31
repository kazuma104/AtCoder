import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        B = sorted(data[p + 1:p + 1 + N], key=abs)
        p += 1 + N
        if abs(B[0]) == abs(B[-1]):
            plus = sum(1 for b in B if b > 0)
            minus = N - plus
            ok = plus == 0 or minus == 0 or abs(plus - minus) <= 1
        else:
            ok = all(B[i] * B[1] == B[i + 1] * B[0] for i in range(N - 1))
        print("Yes" if ok else "No")


main()
