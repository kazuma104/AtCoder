N, X = map(int, input().split())
d = 0
ans = 1
for l in map(int, input().split()):
    d += l
    if d <= X:
        ans += 1
print(ans)
