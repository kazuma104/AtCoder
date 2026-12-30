N, M = map(int, input().split())
B = sorted(map(int, input().split()), reverse=True)
W = sorted(map(int, input().split()), reverse=True) + [0] * N
ans = 0
for b, w in zip(B, W):
    value = b + max(0, w)
    if value <= 0:
        break
    ans += value
print(ans)
