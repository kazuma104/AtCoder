def main():
    N, X = map(int, input().split())
    Y = list(map(int, input().split()))
    Z = list(map(int, input().split()))
    hammer = dict(zip(Y, Z))  # 壁の場所 → ハンマーの場所
    points = Y + Z + [X]
    L = [0] + sorted((p for p in points if p < 0), reverse=True)
    R = [0] + sorted(p for p in points if p > 0)
    INF = 10**18
    goal_i = L.index(X) if X < 0 else INF
    goal_j = R.index(X) if X > 0 else INF
    n, m = len(L), len(R)
    need_r = [hammer.get(p, 0) for p in R]  # 0 なら、いつでも通れる
    best = INF
    old0, old1 = [INF] * m, [INF] * m  # 1 つ前の i の、左端・右端にいるとき
    for i in range(n):
        new0, new1 = [INF] * m, [INF] * m
        l = L[i]
        need = hammer.get(l, 0)
        for j in range(m):
            r = R[j]
            if i == 0 and j == 0:
                new0[0] = new1[0] = 0
            if i > 0 and L[i - 1] <= need <= r:  # 左へ広げる
                a = old0[j] + L[i - 1] - l
                b = old1[j] + r - l
                new0[j] = a if a < b else b
            if j > 0 and l <= need_r[j] <= R[j - 1]:  # 右へ広げる
                a = new1[j - 1] + r - R[j - 1]
                b = new0[j - 1] + r - l
                new1[j] = a if a < b else b
            if i >= goal_i or j >= goal_j:
                x = new0[j] if new0[j] < new1[j] else new1[j]
                if x < best:
                    best = x
        old0, old1 = new0, new1
    print(best if best < INF else -1)


main()
