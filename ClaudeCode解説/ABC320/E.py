import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
line = list(range(N))
away = []
got = [0] * N
for _ in range(M):
    t, w, s = map(int, input().split())
    while away and away[0][0] <= t:
        heappush(line, heappop(away)[1])
    if line:
        i = heappop(line)
        got[i] += w
        heappush(away, (t + s, i))
print("\n".join(map(str, got)))
