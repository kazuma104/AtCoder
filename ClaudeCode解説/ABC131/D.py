import sys
input = sys.stdin.readline

N = int(input())
jobs = [tuple(map(int, input().split())) for _ in range(N)]
jobs.sort(key=lambda job: job[1])

now = 0
ok = True
for a, b in jobs:
    now += a
    if now > b:
        ok = False
print("Yes" if ok else "No")
