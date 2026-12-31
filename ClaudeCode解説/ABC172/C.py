N, M, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

total = sum(B)  # 今読んでいる合計の時間
j = M
best = 0
for i in range(N + 1):
    if i > 0:
        total += A[i - 1]
    while j > 0 and total > K:
        j -= 1
        total -= B[j]
    if total > K:  # A だけでも時間が足りない
        break
    best = max(best, i + j)
print(best)
