N, K = map(int, input().split())
r = sorted(int(a) % K for a in input().split())
ans = r[-1] - r[0]
for x, y in zip(r, r[1:]):
    ans = min(ans, x + K - y)
print(ans)
