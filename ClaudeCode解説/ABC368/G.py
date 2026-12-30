import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:1 + N]
    B = [0] + data[1 + N:1 + 2 * N]
    bit = A[:]
    for i in range(1, N + 1):
        j = i + (i & -i)
        if j <= N:
            bit[j] += bit[i]
    W = 60
    words = [0] * (N // W + 2)  # B >= 2 の場所
    for i in range(1, N + 1):
        if B[i] >= 2:
            words[i // W] |= 1 << i % W
    out = []
    p = 2 + 2 * N
    for _ in range(data[1 + 2 * N]):
        t, x, y = data[p], data[p + 1], data[p + 2]
        p += 3
        if t == 1:
            d = y - A[x]
            A[x] = y
            while x <= N:
                bit[x] += d
                x += x & -x
        elif t == 2:
            if (B[x] >= 2) != (y >= 2):
                words[x // W] ^= 1 << x % W
            B[x] = y
        else:
            l, r = x, y
            v = 0
            done = 0  # done 番目までの A の合計
            i = l - 1
            while i:
                done += bit[i]
                i &= i - 1
            k = l // W
            word = words[k] >> l % W << l % W
            last = r // W
            while True:
                while word == 0 and k < last:
                    k += 1
                    word = words[k]
                if word == 0:
                    break
                low = word & -word
                word ^= low
                q = k * W + low.bit_length() - 1
                if q > r:
                    break
                s = 0  # q-1 番目までの合計
                i = q - 1
                while i:
                    s += bit[i]
                    i &= i - 1
                v += s - done
                a = v + A[q]
                b = v * B[q]
                v = a if a > b else b
                done = s + A[q]
            s = 0
            i = r
            while i:
                s += bit[i]
                i &= i - 1
            out.append(v + s - done)
    print("\n".join(map(str, out)))


main()
