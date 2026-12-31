L, R = map(int, input().split())
count = [0] * (R + 1)
ans = 0
for g in range(R, 1, -1):
    c = R // g - (L - 1) // g  # g の倍数の個数
    if c > 0:
        count[g] = c * c - sum(count[2 * g::g])
        ans += count[g]
for x in range(max(2, L), R + 1):
    ans -= 2 * (R // x) - 1
print(ans)
