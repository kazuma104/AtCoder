import sys
input = sys.stdin.readline

N, C = map(int, input().split())
events = []
for _ in range(N):
    a, b, c = map(int, input().split())
    events.append((a, c))
    events.append((b + 1, -c))
events.sort()

ans = 0
now = 0  # 1日の料金の合計
day = 0
for d, change in events:
    ans += min(now, C) * (d - day)
    now += change
    day = d
print(ans)
