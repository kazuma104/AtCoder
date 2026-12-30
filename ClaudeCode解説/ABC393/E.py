import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    K = data[1]
    A = data[2:]
    TOP = max(A) + 1
    count = [0] * TOP
    for a in A:
        count[a] += 1
    best = [1] * TOP
    for d in range(1, TOP):
        multiples = 0
        for m in range(d, TOP, d):
            multiples += count[m]
        if multiples >= K:
            for m in range(d, TOP, d):
                best[m] = d
    print("\n".join([str(best[a]) for a in A]))


main()
