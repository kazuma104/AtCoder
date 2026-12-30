import sys
input = sys.stdin.readline

N = int(input())
events = [tuple(map(int, input().split())) for _ in range(N)]
need = [0] * (N + 1)
now = best = 0
take = []
for t, x in reversed(events):
    if t == 2:
        need[x] += 1
        now += 1
        best = max(best, now)
    elif need[x] > 0:
        need[x] -= 1
        now -= 1
        take.append(1)
    else:
        take.append(0)
if now > 0:
    print(-1)
else:
    print(best)
    print(*reversed(take))
