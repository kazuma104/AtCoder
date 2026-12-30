import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    Q = data[2 + N]
    count = [0] * (M + 1)
    for a in A:
        count[a] += 1
    top = max(count)
    s = [0] * (top + 1)
    for v in range(1, M + 1):
        s[count[v]] += 1
    total = []  # total[c] = 段階 c が終わるまでに加わる個数
    t = 0
    for c in range(top):
        if c > 0:
            s[c] += s[c - 1]
        t += s[c]
        total.append(t)
    ans = [0] * Q
    ask = []  # (加わった順番) * Q + (クエリの番号)
    for q in range(Q):
        x = data[3 + N + q]
        if x <= N:
            ans[q] = A[x - 1]
            continue
        x -= N
        if x > t:
            ans[q] = (x - t - 1) % M + 1
            continue
        ask.append(x * Q + q)
    bit = [0] * (M + 1)
    big = 1 << M.bit_length()
    BIG = M + 1
    order = sorted([count[v] * BIG + v for v in range(1, M + 1)])  # 回数の少ない順
    i = c = 0
    for x in sorted(ask):
        x, q = divmod(x, Q)
        while total[c] < x:  # 段階 c を求める
            c += 1
        k = x - (total[c - 1] if c > 0 else 0)
        while i < M and order[i] < (c + 1) * BIG:
            v = order[i] % BIG
            i += 1
            while v <= M:
                bit[v] += 1
                v += v & -v
        pos = 0
        step = big
        while step:
            p = pos + step
            if p <= M and bit[p] < k:
                pos = p
                k -= bit[p]
            step >>= 1
        ans[q] = pos + 1
    print("\n".join(map(str, ans)))


main()
