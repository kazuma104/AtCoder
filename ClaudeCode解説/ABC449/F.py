import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, h, w, N = data[:5]
    R, C = data[5::2], data[6::2]
    xs = sorted(set(C) | {0, W + 1})
    index = {x: i for i, x in enumerate(xs)}
    size = 1 << len(xs).bit_length()
    left = [-1] * (2 * size)
    right = [-1] * (2 * size)
    free = [0] * (2 * size)

    def change(i, x):  # 列 xs[i] を入れる（x = -1 なら消す）
        i += size
        left[i] = right[i] = x
        i >>= 1
        while i:
            a, b = 2 * i, 2 * i + 1
            if left[a] < 0:
                left[i], right[i], free[i] = left[b], right[b], free[b]
            elif left[b] < 0:
                left[i], right[i], free[i] = left[a], right[a], free[a]
            else:
                left[i], right[i] = left[a], right[b]
                gap = left[b] - right[a] - w
                free[i] = free[a] + free[b] + (gap if gap > 0 else 0)
            i >>= 1

    change(0, 0)
    change(len(xs) - 1, W + 1)
    last = H - h + 1  # 一番上の行 r の最大
    events = []
    for r, c in zip(R, C):
        events.append((max(1, r - h + 1), index[c], 1))
        if r + 1 <= last:
            events.append((r + 1, index[c], -1))
    events.sort()
    count = [0] * len(xs)
    ans = 0
    now = 1
    for r, i, d in events:
        if r > last:
            break
        if r > now:
            ans += (r - now) * free[1]
            now = r
        count[i] += d
        if d == 1 and count[i] == 1:
            change(i, xs[i])
        elif d == -1 and count[i] == 0:
            change(i, -1)
    ans += (last + 1 - now) * free[1]
    print(ans)


main()
