import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, B, Q = data[:3]
    size = 1
    while size < N:
        size *= 2
    total = [0] * (2 * size)
    best = [-(10**18)] * (2 * size)  # 先頭からの合計の最大
    for i in range(N):
        total[size + i] = best[size + i] = data[3 + i] - B
    for v in range(size - 1, 0, -1):
        a = 2 * v
        total[v] = total[a] + total[a + 1]
        best[v] = max(best[a], total[a] + best[a + 1])
    out = []
    pos = 3 + N
    for _ in range(Q):
        v = size + data[pos] - 1
        total[v] = best[v] = data[pos + 1] - B
        pos += 2
        v >>= 1
        while v:
            a = 2 * v
            t = total[a]
            total[v] = t + total[a + 1]
            x = t + best[a + 1]
            y = best[a]
            best[v] = x if x > y else y
            v >>= 1
        if best[1] < 0:
            out.append(B + total[1] / N)
            continue
        v = 1
        s = 0
        while v < size:
            v *= 2
            if s + best[v] < 0:  # 左にはない
                s += total[v]
                v += 1
        s += total[v]
        out.append(B + s / (v - size + 1))
    print("\n".join(map(str, out)))


main()
