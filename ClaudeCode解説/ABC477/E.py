import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    D = data[2 + N:2 + 2 * N]
    for i in range(2 * N):
        i %= N
        j = (i + 1) % N
        D[j] = min(D[j], D[i] + A[i])
    for i in range(2 * N, 0, -1):
        i %= N
        D[i - 1] = min(D[i - 1], D[i] + A[i - 1])
    P = [0]
    for a in A:
        P.append(P[-1] + a)
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 2 * Q, 2):
        s, t = data[q] - 1, data[q + 1] - 1
        if t == N:
            out.append(D[s])
        else:
            x = P[t] - P[s]
            out.append(min(x, P[N] - x, D[s] + D[t]))
    print("\n".join(map(str, out)))


main()
