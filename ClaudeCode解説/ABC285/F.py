import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = [0] + [ord(c) - 97 for c in data[1]] + [26]  # 両端は特別な値
    S[0] = -1
    SHIFT = 20
    one = [1 << (SHIFT * c) for c in range(27)]
    MARK = one[26]  # 「次の文字の方が小さい」印
    mask = (1 << SHIFT) - 1

    value = [0] * (N + 1)
    for i in range(1, N + 1):
        value[i] = one[S[i]] + (MARK if S[i] > S[i + 1] else 0)
    tree = [0] * (N + 1)
    for i in range(1, N + 1):  # BIT を作る
        tree[i] += value[i]
        j = i + (i & -i)
        if j <= N:
            tree[j] += tree[i]
    total = sum(value)

    def update(i):  # i 番目の値を計算し直す
        nonlocal total
        new = one[S[i]] + (MARK if S[i] > S[i + 1] else 0)
        d = new - value[i]
        value[i] = new
        total += d
        while i <= N:
            tree[i] += d
            i += i & -i

    def prefix(i):
        s = 0
        while i > 0:
            s += tree[i]
            i &= i - 1
        return s

    out = []
    pos = 3
    for _ in range(int(data[2])):
        if data[pos] == "1":
            x = int(data[pos + 1])
            S[x] = ord(data[pos + 2]) - 97
            update(x)
            if x > 1:
                update(x - 1)
        else:
            l, r = int(data[pos + 1]), int(data[pos + 2])
            before = prefix(l - 1)
            marks = (prefix(r - 1) - before) >> (SHIFT * 26)
            ok = marks == 0
            a, b = S[l], S[r]
            if ok and b - a >= 2:
                middle = (one[b] - 1) ^ (one[a + 1] - 1)  # a+1 〜 b-1 の文字の部分
                ok = (prefix(r) - before) & middle == total & middle
            out.append("Yes" if ok else "No")
        pos += 3
    print("\n".join(out))


main()
