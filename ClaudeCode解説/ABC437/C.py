import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        W = data[p + 1:p + 1 + 2 * N:2]
        P = data[p + 2:p + 2 + 2 * N:2]
        p += 1 + 2 * N
        rest = sum(P)
        ans = 0
        for cost in sorted([w + q for w, q in zip(W, P)]):
            rest -= cost
            if rest < 0:
                break
            ans += 1
        print(ans)


main()
