import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        A = data[p + 1:p + 1 + 2 * N:2]
        B = data[p + 2:p + 2 + 2 * N:2]
        p += 1 + 2 * N
        gain = sorted([a - b for a, b in zip(A, B)], reverse=True)
        cheap = min(A)
        best = now = sum(A)
        for k in range(1, N + 1):
            now -= gain[k - 1]
            best = min(best, now + max(0, 2 * k - N) * cheap)
        out.append(best)
    print("\n".join(map(str, out)))


main()
