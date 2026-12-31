import sys
input = sys.stdin.readline

L, n, m = map(int, input().split())
P = [list(map(int, input().split())) for _ in range(n)]
Q = [list(map(int, input().split())) for _ in range(m)]
i = j = 0
ans = 0
while i < n and j < m:
    step = min(P[i][1], Q[j][1])
    if P[i][0] == Q[j][0]:
        ans += step
    P[i][1] -= step
    Q[j][1] -= step
    if P[i][1] == 0:
        i += 1
    if Q[j][1] == 0:
        j += 1
print(ans)
