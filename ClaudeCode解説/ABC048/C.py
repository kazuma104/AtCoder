N, x = map(int, input().split())
a = list(map(int, input().split()))

ans = 0
if a[0] > x:  # 1番目の箱だけで超えている分
    ans += a[0] - x
    a[0] = x
for i in range(1, N):
    over = a[i - 1] + a[i] - x
    if over > 0:
        a[i] -= over  # 右の箱から食べる
        ans += over
print(ans)
