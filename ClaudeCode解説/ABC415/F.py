import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = list(data[2])
    size = 1
    while size < N:
        size *= 2
    S += [0] * (size - N)
    left = [1] * (2 * size)
    right = [1] * (2 * size)
    best = [1] * (2 * size)

    def update(v, half, m):  # m は、右の区間の最初の場所
        a, b = 2 * v, 2 * v + 1
        x, y = best[a], best[b]
        if y > x:
            x = y
        l, r = left[a], right[b]
        if S[m - 1] == S[m]:
            y = right[a] + left[b]
            if y > x:
                x = y
            if l == half:
                l += left[b]
            if r == half:
                r += right[a]
        best[v] = x
        left[v] = l
        right[v] = r

    half = 1
    start = size // 2
    while start:
        for v in range(start, 2 * start):
            update(v, half, (v - start) * 2 * half + half)
        half *= 2
        start //= 2
    out = []
    p = 3
    for _ in range(Q):
        if data[p] == b"1":
            i = int(data[p + 1]) - 1
            S[i] = data[p + 2][0]
            v = (i + size) >> 1
            half = 1
            while v:
                update(v, half, i // (2 * half) * 2 * half + half)
                v >>= 1
                half *= 2
        else:
            l, r = int(data[p + 1]) - 1, int(data[p + 2])
            # 左から順に、できるだけ大きい区間をつないでいく
            now = 0  # 今までの右はしから続く長さ
            ans = 0
            while l < r:
                v = l + size
                length = 1
                while v & 1 == 0 and l + 2 * length <= r:
                    v >>= 1
                    length *= 2
                if now and S[l - 1] == S[l]:
                    x = now + left[v]
                    if x > ans:
                        ans = x
                    if right[v] == length:
                        now += length
                    else:
                        now = right[v]
                else:
                    now = right[v]
                if best[v] > ans:
                    ans = best[v]
                l += length
            out.append(ans)
        p += 3
    print("\n".join(map(str, out)))


main()
