N = int(input())
top = 0
ans = 0
for h in map(int, input().split()):
    if h >= top:
        ans += 1
        top = h
print(ans)
