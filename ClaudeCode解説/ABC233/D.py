N, K = map(int, input().split())
A = list(map(int, input().split()))
count = {0: 1}  # 今までの累積和の個数（S_0 = 0）
total = 0
ans = 0
for a in A:
    total += a
    ans += count.get(total - K, 0)
    count[total] = count.get(total, 0) + 1
print(ans)
