import sys
input = sys.stdin.readline

N = int(input())
t0, x0, y0 = 0, 0, 0
ok = True
for _ in range(N):
    t, x, y = map(int, input().split())
    dt = t - t0
    d = abs(x - x0) + abs(y - y0)
    if d > dt or d % 2 != dt % 2:
        ok = False
    t0, x0, y0 = t, x, y
print("Yes" if ok else "No")
