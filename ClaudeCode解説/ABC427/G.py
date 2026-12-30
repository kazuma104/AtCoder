import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A, B = data[0], data[1], data[2]
    P = data[3:3 + N]
    queries = []  # (何個もらうか, 最初のテンション)
    for i in range(4 + N, 4 + N + 2 * data[3 + N], 2):
        if data[i] == 1:
            P.append(data[i + 1])
        else:
            queries.append((len(P), data[i + 1]))
    n = len(P)
    INF = 1 << 60
    # levels[h] には、長さ 2^h のかたまりの列（長さ 2^h + 2、最後は INF）を続けて入れる
    level = []
    for p in P:
        level += [-INF, p + 1, INF]
    levels = [level]
    size = 1
    while 2 * size <= n:
        old = levels[-1]
        w = size + 2
        W = 2 * size + 2
        blocks = n // (2 * size)
        new = [INF] * (blocks * W)
        for b in range(blocks):
            left, right = 2 * b * w, (2 * b + 1) * w
            base = b * W
            j = 0
            for i in range(size + 1):
                low, high = old[left + i], old[left + i + 1] - 1
                d = (size - i) * A - i * B
                while j <= size and high + d >= old[right + j]:
                    x = old[right + j] - d
                    if x < low:
                        x = low
                    if x < new[base + i + j]:
                        new[base + i + j] = x
                    j += 1
                if j > 0:
                    j -= 1
            new[base] = -INF
        levels.append(new)
        size *= 2
    out = []
    for m, x in queries:
        h = len(levels) - 1
        start = 0
        while start < m:
            size = 1 << h
            if start + size <= m:
                c = levels[h]
                base = (start >> h) * (size + 2)
                low, high = 0, size + 1  # c[low] <= x < c[high]
                while high - low > 1:
                    k = (low + high) // 2
                    if c[base + k] <= x:
                        low = k
                    else:
                        high = k
                x += (size - low) * A - low * B
                start += size
            h -= 1
        out.append(x)
    print("\n".join(map(str, out)))


main()
