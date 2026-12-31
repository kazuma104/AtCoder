import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    p = 2 + N
    total = N + Q
    # 場所の順に並べた組。at[i] = 場所 i の組の始まり
    count = [1] * (N + 1)
    for q in range(p, p + 5 * Q, 5):
        count[data[q] - 1] += 1
    at = [0] * (N + 2)
    for i in range(N):
        at[i + 1] = at[i] + count[i]
    value = [0] * total
    last = at[:N]  # 場所ごとの、今使っている組
    for i in range(N):
        value[at[i]] = data[2 + i]
    follow = at[:N]
    for q in range(p, p + 5 * Q, 5):
        c = data[q] - 1
        follow[c] += 1
        value[follow[c]] = data[q + 1]
    order = sorted([(-v << 20) + i for i, v in enumerate(value)])
    rank = [0] * total
    for k, x in enumerate(order):
        rank[x & 1048575] = k
    big = [value[x & 1048575] for x in order]

    HALF = 500000000
    height = max(1, (total - 1).bit_length())
    before = []  # 段ごとの、「前から i 個のうち桁が 0 の個数」
    zeros = []
    bits = []
    line = rank
    alive = [False] * total  # 今使っている組か
    for i in last:
        alive[i] = True
    used = alive
    for h in range(height - 1, -1, -1):
        c = [0] * (total + 1)
        first, second, u1, u2 = [], [], [], []
        k = 0
        for i in range(total):
            x = line[i]
            if x >> h & 1:
                second.append(x)
                u2.append(used[i])
            else:
                first.append(x)
                u1.append(used[i])
                k += 1
            c[i + 1] = k
        bit = [0] * (k + 1)
        for i in range(k):
            if u1[i]:
                bit[i + 1] += ((big[first[i]] - HALF) << 17) + 1
            j = (i + 1) + ((i + 1) & -(i + 1))
            if j <= k:
                bit[j] += bit[i + 1]
        before.append(c)
        zeros.append(k)
        bits.append(bit)
        line = first + second
        used = u1 + u2

    def change(i, sign):  # 組 i を使う（1）、使わない（-1）
        w = (((value[i] - HALF) << 17) + 1) * sign
        for h in range(height):
            c = before[h]
            z = zeros[h]
            if c[i + 1] > c[i]:
                i = c[i]
                bit = bits[h]
                j = i + 1
                while j <= z:
                    bit[j] += w
                    j += j & -j
            else:
                i += z - c[i]

    out = []
    for q in range(p, p + 5 * Q, 5):
        c = data[q] - 1
        change(last[c], -1)
        alive[last[c]] = False
        last[c] += 1
        change(last[c], 1)
        alive[last[c]] = True
        l, r, k = at[data[q + 2] - 1], at[data[q + 3]], data[q + 4]
        number = 0
        leaf = 0
        for h in range(height):
            c = before[h]
            a, b = c[l], c[r]
            bit = bits[h]
            w = 0
            j = b
            while j > a:
                w += bit[j]
                j &= j - 1
            i = a
            while i > j:
                w -= bit[i]
                i &= i - 1
            n = w & 131071
            s = (w >> 17) + n * HALF
            if s >= k:
                l, r = a, b
                leaf = leaf * 2
            else:
                k -= s
                number += n
                z = zeros[h]
                l += z - a
                r += z - b
                leaf = leaf * 2 + 1
        # 最後の 1 個が、区間の中で使われているか
        if l < r and alive[order[leaf] & 1048575] and big[leaf] >= k:
            out.append(number + 1)
        else:
            out.append(-1)
    print("\n".join(map(str, out)))


main()
