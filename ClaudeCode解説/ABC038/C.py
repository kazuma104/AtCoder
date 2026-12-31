N = int(input())
a = list(map(int, input().split()))

ans = 0
length = 0
for i in range(N):
    if i > 0 and a[i - 1] < a[i]:
        length += 1
    else:
        length = 1
    ans += length
print(ans)
