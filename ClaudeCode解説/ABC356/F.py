import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q, K = data[0], data[1]
    values = sorted(set(data[3::2]))
    number = {x: i + 1 for i, x in enumerate(values)}
    values = [0] + values
    n = len(values) - 1
    LOG = 1 << n.bit_length() - 1
    elements = [0] * (n + 1)
    heads = [0] * (n + 1)

    def add(bit, i, x):
        while i <= n:
            bit[i] += x
            i += i & -i

    def count(bit, i):  # i 以下の個数
        s = 0
        while i:
            s += bit[i]
            i &= i - 1
        return s

    def find(bit, k):  # k 番目の場所（なければ n + 1）
        p = 0
        step = LOG
        while step:
            if p + step <= n and bit[p + step] < k:
                p += step
                k -= bit[p]
            step >>= 1
        return p + 1

    inside = [False] * (n + 2)
    is_head = [False] * (n + 2)

    def set_head(i, flag):
        if is_head[i] != flag:
            is_head[i] = flag
            add(heads, i, 1 if flag else -1)

    out = []
    for q in range(2, 2 + 2 * Q, 2):
        i = number[data[q + 1]]
        if data[q] == 1:
            r = count(elements, i)
            if inside[i]:
                a = find(elements, r - 1) if r > 1 else 0
                b = find(elements, r + 1)
                inside[i] = False
                add(elements, i, -1)
                set_head(i, False)
                if b <= n:
                    set_head(b, a == 0 or values[b] - values[a] > K)
            else:
                a = find(elements, r) if r > 0 else 0
                b = find(elements, r + 1)
                inside[i] = True
                add(elements, i, 1)
                set_head(i, a == 0 or values[i] - values[a] > K)
                if b <= n:
                    set_head(b, values[b] - values[i] > K)
        else:
            c = count(heads, i)
            l = find(heads, c)
            r = find(heads, c + 1)
            out.append(count(elements, r - 1) - count(elements, l - 1))
    print("\n".join(map(str, out)))


main()
