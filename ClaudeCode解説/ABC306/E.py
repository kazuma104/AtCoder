import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K, Q = data[:3]
    A = [0] * N
    upper = [i < K for i in range(N)]
    # 値 * N + 番号 を 1 つの数にする
    top = list(range(K))
    rest = [-i for i in range(K, N)]
    heapify(rest)
    total = 0
    out = []
    for q in range(3, 3 + 2 * Q, 2):
        i, y = data[q] - 1, data[q + 1]
        if upper[i]:
            total += y - A[i]
            A[i] = y
            heappush(top, y * N + i)
        else:
            A[i] = y
            heappush(rest, -(y * N + i))
        # 古いものを捨てる
        while not upper[top[0] % N] or A[top[0] % N] != top[0] // N:
            heappop(top)
        while rest and (upper[-rest[0] % N] or A[-rest[0] % N] != -rest[0] // N):
            heappop(rest)
        if rest and -rest[0] > top[0]:
            a, b = heappop(top), -heappop(rest)
            upper[a % N], upper[b % N] = False, True
            heappush(top, b)
            heappush(rest, -a)
            total += b // N - a // N
        out.append(total)
    print("\n".join(map(str, out)))


main()
