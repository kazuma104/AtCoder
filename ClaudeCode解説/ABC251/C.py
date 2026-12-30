import sys
input = sys.stdin.readline

seen = set()
best = -1
answer = 0
for i in range(1, int(input()) + 1):
    s, t = input().split()
    if s in seen:
        continue
    seen.add(s)
    if int(t) > best:
        best = int(t)
        answer = i
print(answer)
