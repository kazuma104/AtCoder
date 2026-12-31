N, K = map(int, input().split())
a = list(map(int, input().split()))

ans = 0
r = 0
total = 0  # a[l] から a[r-1] までの合計
for l in range(N):
    while r < N and total < K:
        total += a[r]
        r += 1
    if total < K:  # 右端まで伸ばしても足りない
        break
    ans += N - r + 1
    total -= a[l]
print(ans)
