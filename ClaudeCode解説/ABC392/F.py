def main():
    N = int(input())
    P = list(map(int, input().split()))
    bit = [i & -i for i in range(N + 1)]  # 全部の場所が空き
    top = 1
    while top * 2 <= N:
        top *= 2
    ans = [0] * N
    for i in range(N - 1, -1, -1):
        k = P[i]  # k 番目の空き
        p = 0
        w = top
        while w:
            q = p + w
            if q <= N and bit[q] < k:
                k -= bit[q]
                p = q
            w >>= 1
        ans[p] = i + 1  # p は 0 から数えた場所
        q = p + 1
        while q <= N:  # 埋まったので 1 減らす
            bit[q] -= 1
            q += q & -q
    print(*ans)


main()
