import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    value = [0] + [data[i] - i for i in range(1, N + 1)] + [0]  # かたまりの値（始まりの番号で）
    end = list(range(N + 2))  # かたまりの終わり
    begin = [True] * (N + 2)  # かたまりの始まりか
    bit = [i & -i for i in range(N + 1)]
    LOG = 1 << N.bit_length() - 1

    def add(i, x):
        while i <= N:
            bit[i] += x
            i += i & -i

    def find(i):  # i 番目の人のかたまりの始まり
        if begin[i]:
            return i
        k = 0
        while i:
            k += bit[i]
            i &= i - 1
        p = 0
        step = LOG
        while step:
            if p + step <= N and bit[p + step] < k:
                p += step
                k -= bit[p]
            step >>= 1
        return p + 1

    def set_begin(i):
        if not begin[i]:
            begin[i] = True
            add(i, 1)

    def remove_begin(i):
        if begin[i]:
            begin[i] = False
            add(i, -1)

    ans = 0
    for q in range(N + 2, len(data), 2):
        t, g = data[q], data[q + 1]
        g -= t
        s = find(t)
        v = value[s]
        if v == g:
            continue
        e = end[s]
        if v < g:  # 右へ：t 以後
            if s < t:
                end[s] = t - 1
                set_begin(t)
            ans += (e - t + 1) * (g - v)
            while e < N and value[e + 1] < g:
                s = e + 1
                e = end[s]
                ans += (e - s + 1) * (g - value[s])
                remove_begin(s)
            value[t] = g
            end[t] = e
        else:  # 左へ：t 以前
            if t < e:
                set_begin(t + 1)
                value[t + 1] = v
                end[t + 1] = e
            ans += (t - s + 1) * (v - g)
            while s > 1:
                p = find(s - 1)
                if value[p] <= g:
                    break
                ans += (s - p) * (value[p] - g)
                remove_begin(s)
                s = p
            value[s] = g
            end[s] = t
    print(ans)


main()
