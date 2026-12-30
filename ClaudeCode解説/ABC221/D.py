import sys
input = sys.stdin.readline

N = int(input())
events = []
for _ in range(N):
    a, b = map(int, input().split())
    events.append((a, 1))
    events.append((a + b, -1))
events.sort()

days = [0] * (N + 1)
people = 0
last = 0
for day, change in events:
    days[people] += day - last
    people += change
    last = day
print(*days[1:])
