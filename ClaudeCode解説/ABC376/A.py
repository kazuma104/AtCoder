N, C = map(int, input().split())
last = -10 ** 9
ans = 0
for t in map(int, input().split()):
    if t - last >= C:
        ans += 1
        last = t
print(ans)
