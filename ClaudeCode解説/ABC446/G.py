def main():
    MOD = 998244353
    N = int(input())
    A = list(map(int, input().split()))
    places = [[] for _ in range(N + 1)]  # 値ごとの場所（1 から）
    # total[i] = 場所 0 〜 i-1 の dp の合計。場所 0 は「何もない」
    total = [0, 1]
    for i, v in enumerate(A, 1):
        P = places[v]
        P.append(i)
        c = len(P)
        x = 0
        if c >= v:
            start = P[c - v - 1] + 1 if c > v else 0
            x = total[P[c - v]] - total[start]
        total.append((total[i] + x) % MOD)
    print((total[N + 1] - 1) % MOD)


main()
