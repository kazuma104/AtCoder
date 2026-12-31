N = int(input())
s = list(map(int, input().split()))

best = 0  # 1回で N-1 まで飛ぶ場合は 0 点
for C in range(1, N):
    score = 0
    for left in range(C, N, C):  # left = k × C
        A = N - 1 - left
        B = A - C
        if B <= 0:
            break
        if (N - 1) % C == 0 and A <= left:  # 同じ蓮に2回乗る
            break
        score += s[left] + s[A]
        best = max(best, score)
print(best)
