N, M, K = map(int, input().split())
back = [False] * (N + 1)
if K > 0:
    for a in map(int, input().split()):
        back[a] = True

run = longest = 0  # 「戻る」マスが続く長さ
for b in back:
    run = run + 1 if b else 0
    longest = max(longest, run)

if longest >= M:
    print(-1)
else:
    # E[i] = a[i] * x + b[i]
    a = [0.0] * (N + M + 1)
    b = [0.0] * (N + M + 1)
    sum_a = sum_b = 0.0  # 直後の M 個の合計
    for i in range(N - 1, -1, -1):
        sum_a += a[i + 1] - a[i + 1 + M] if i + 1 + M <= N + M else a[i + 1]
        sum_b += b[i + 1] - b[i + 1 + M] if i + 1 + M <= N + M else b[i + 1]
        if back[i]:
            a[i] = 1.0
        else:
            a[i] = sum_a / M
            b[i] = sum_b / M + 1
    print(b[0] / (1 - a[0]))
