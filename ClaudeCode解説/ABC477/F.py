import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[0], data[1], data[2]
    p = 3 + 2 * N
    ask = [[] for _ in range(N + 1)]  # 行ごとに答える質問（+ と -）
    for q in range(Q):
        a, b = data[p + 4 * q], data[p + 4 * q + 1]
        ask[a - 1].append(2 * q)
        ask[b].append(2 * q + 1)
    bit = [0] * (M + 1)
    SHIFT = 40  # （係数）× 2^40 + （定数）
    HALF = 1 << 39
    ans = [0] * Q
    for i in range(1, N + 1):
        l, r = data[2 * i + 1], data[2 * i + 2]
        w = (1 << SHIFT) + 1 - l
        while l <= M:
            bit[l] += w
            l += l & -l
        w = r - (1 << SHIFT)
        while r <= M:
            bit[r] += w
            r += r & -r
        for z in ask[i]:
            q = z >> 1
            c, d = data[p + 4 * q + 2] - 1, data[p + 4 * q + 3]
            x, s = d, 0
            while x:
                s += bit[x]
                x &= x - 1
            k = (s + HALF) >> SHIFT
            total = k * d + s - (k << SHIFT)
            x, s = c, 0
            while x:
                s += bit[x]
                x &= x - 1
            k = (s + HALF) >> SHIFT
            total -= k * c + s - (k << SHIFT)
            ans[q] += total if z & 1 else -total
    print("\n".join(map(str, ans)))


main()
