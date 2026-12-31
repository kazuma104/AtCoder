N, K = map(int, input().split())
seen = {0}
s = 0
ans = 0
for a in map(int, input().split()):
    s = (s + a) % K
    if s in seen:
        ans += 1
        seen = {s}
    else:
        seen.add(s)
print(ans)
