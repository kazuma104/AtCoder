N = int(input())
now = 0
last = 0
for _ in range(N):
    T, V = map(int, input().split())
    now = max(0, now - (T - last)) + V
    last = T
print(now)
