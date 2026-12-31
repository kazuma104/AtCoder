import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    P = [0] + data[2:2 + N]
    R = [0] * (N + 1)
    for i in range(1, N + 1):
        R[P[i]] = i
    p = 2 + N
    for _ in range(Q):
        if data[p] == 1:
            x, y = data[p + 1], data[p + 2]
            p += 3
            a, b = P[x], P[y]
            P[x], P[y] = b, a
            R[a], R[b] = y, x
        else:
            p += 1
            P, R = R, P
    print(*P[1:])


main()
