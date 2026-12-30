def main():
    N, K = map(int, input().split())
    P = list(map(int, input().split()))
    bit = [0] * (N + 1)
    BIG = 1 << 20
    l1 = l2 = 0  # K 以下の窓、K - 1 以下の窓の左はし
    x1 = x2 = 0  # 転倒数
    ans = 0
    for r in range(N):
        p = P[r]
        s = 0
        i = p
        while i:
            s += bit[i]
            i &= i - 1
        x1 += (r - l1) - s % BIG
        x2 += (r - l2) - s // BIG
        i = p
        while i <= N:
            bit[i] += 1 + BIG
            i += i & -i
        while x1 > K:
            p = P[l1]
            l1 += 1
            i = p
            while i <= N:
                bit[i] -= 1
                i += i & -i
            s = 0
            i = p
            while i:
                s += bit[i]
                i &= i - 1
            x1 -= s % BIG
        while x2 > K - 1 and l2 <= r:
            p = P[l2]
            l2 += 1
            i = p
            while i <= N:
                bit[i] -= BIG
                i += i & -i
            s = 0
            i = p
            while i:
                s += bit[i]
                i &= i - 1
            x2 -= s // BIG
        ans += l2 - l1
    print(ans)


main()
