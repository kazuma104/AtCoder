def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    bit = [0] * (M + 1)

    def add(p):  # 余り p を加える
        i = p + 1
        while i <= M:
            bit[i] += 1
            i += i & -i

    add(0)
    p = 0
    total = 0  # 今までの P の合計
    ans = 0
    for r, a in enumerate(A, 1):
        p = (p + a) % M
        small = 0  # p 以下の個数
        i = p + 1
        while i:
            small += bit[i]
            i &= i - 1
        ans += p * r - total + M * (r - small)
        add(p)
        total += p
    print(ans)


main()
