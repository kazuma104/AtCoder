N, K = map(int, input().split())
ans = 1
rest = K
for a in map(int, input().split()):
    if rest < a:
        ans += 1
        rest = K
    rest -= a
print(ans)
