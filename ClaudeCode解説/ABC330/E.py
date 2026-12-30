import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    count = [0] * (N + 1)
    for a in A:
        if a <= N:
            count[a] += 1
    missing = [v for v in range(N + 1) if count[v] == 0]
    heapify(missing)
    out = []
    for q in range(2 + N, 2 + N + 2 * Q, 2):
        i, x = data[q] - 1, data[q + 1]
        old = A[i]
        if old <= N:
            count[old] -= 1
            if count[old] == 0:
                heappush(missing, old)
        A[i] = x
        if x <= N:
            count[x] += 1
        while count[missing[0]] > 0:
            heappop(missing)
        out.append(missing[0])
    print("\n".join(map(str, out)))


main()
