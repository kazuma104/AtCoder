N, K = map(int, input().split())
R = sorted(map(int, input().split()))

rate = 0
for r in R[N - K:]:  # 大きい方から K 個を、小さい順に見る
    rate = (rate + r) / 2
print(rate)
