import sys
input = sys.stdin.readline

N, M = map(int, input().split())
most = [0] * (M + 1)
for _ in range(N):
    l, r = map(int, input().split())
    most[r] = max(most[r], l)
low = 0
ans = 0
for r in range(1, M + 1):
    low = max(low, most[r])
    ans += r - low
print(ans)
