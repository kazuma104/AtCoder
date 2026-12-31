N = int(input())
a = [int(input()) - 1 for _ in range(N)]
now = 0
ans = -1
for i in range(1, N + 1):
    now = a[now]
    if now == 1:
        ans = i
        break
print(ans)
