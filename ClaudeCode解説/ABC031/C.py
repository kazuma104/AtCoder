N = int(input())
a = list(map(int, input().split()))

best = -float("inf")
for i in range(N):  # 高橋君の位置
    aoki_best = -float("inf")
    for j in range(N):  # 青木君の位置
        if i == j:
            continue
        T = a[min(i, j):max(i, j) + 1]
        aoki = sum(T[1::2])
        if aoki > aoki_best:  # 同点なら更新しない → 一番左が残る
            aoki_best = aoki
            takahashi = sum(T[0::2])
    best = max(best, takahashi)
print(best)
