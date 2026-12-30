N = int(input())
C = list(map(int, input().split()))
INF = 1 << 60
ans = []
l = 0
while l < N:
    r = l
    while r < N and C[r] == C[l]:
        r += 1
    left = l - 1 if l > 0 else -INF
    right = r if r < N else INF
    for i in range(l, r):
        ans.append(min(i - left, right - i))
    l = r
print(*ans)
