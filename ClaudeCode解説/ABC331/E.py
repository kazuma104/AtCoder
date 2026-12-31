import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, L = data[:3]
    A = data[3:3 + N]
    B = data[3 + N:3 + N + M]
    pairs = data[3 + N + M:]
    bad = {(pairs[2 * i] - 1, pairs[2 * i + 1] - 1) for i in range(L)}
    order = sorted(range(M), key=lambda j: -B[j])
    best = 0
    for i in range(N):
        for j in order:
            if (i, j) not in bad:
                best = max(best, A[i] + B[j])
                break
    print(best)


main()
