N = int(input())
now = 0
for a in map(int, input().split()):
    now = max(0, now + a)
print(now)
