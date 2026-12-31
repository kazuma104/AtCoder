import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[0], data[1], data[2]
    A = data[3:3 + N]
    B = data[3 + N:]
    MOD = 998244353
    g, y = N, M
    while y:
        g, y = y, g % y
    size = M // g  # 輪の長さ
    rounds, rest = divmod(K, N * size)
    place = [0] * M  # B の番号 -> 輪を並べたときの場所
    p = 0
    for r in range(g):
        i = r
        for _ in range(size):
            place[i] = p
            p += 1
            i = (i + N) % M
    count = [0] * (M + 1)
    total = [0] * (M + 1)

    def prefix(i, a):  # 場所 0 〜 i-1 の、min(a, B) の合計
        n = i
        c = s = 0
        while i:
            c += count[i]
            s += total[i]
            i &= i - 1
        return s + a * (n - c)

    order = sorted(range(M), key=B.__getitem__)
    k = 0
    ans = 0
    for i in sorted(range(N), key=A.__getitem__):
        a = A[i]
        while k < M and B[order[k]] <= a:
            j = order[k]
            k += 1
            b = B[j]
            j = place[j] + 1
            while j <= M:
                count[j] += 1
                total[j] += b
                j += j & -j
        start = place[i % M]
        base = start - start % size  # この輪の始まり
        whole = prefix(base + size, a) - prefix(base, a)
        ans += rounds % MOD * (whole % MOD)
        n = rest // N + (i < rest % N)  # 残りの分の個数
        end = start + n
        if end <= base + size:
            ans += prefix(end, a) - prefix(start, a)
        else:
            ans += whole - prefix(start, a) + prefix(end - size, a)
        ans %= MOD
    print(ans)


main()
