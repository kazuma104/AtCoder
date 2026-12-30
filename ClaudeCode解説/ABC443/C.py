N, T = map(int, input().split())
A = list(map(int, input().split())) if N > 0 else []
opened = 0
ans = 0
for a in A:
    if a >= opened:
        ans += a - opened
        opened = a + 100
print(ans + max(0, T - opened))
