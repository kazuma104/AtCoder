N, Z, W = map(int, input().split())
a = list(map(int, input().split()))

ans = abs(a[-1] - W)
if N >= 2:
    ans = max(ans, abs(a[-2] - a[-1]))
print(ans)
