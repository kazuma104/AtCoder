import sys
from bisect import bisect_left
input = sys.stdin.readline

A, B, Q = map(int, input().split())
INF = 10**12
s = [-INF] + [int(input()) for _ in range(A)] + [INF]
t = [-INF] + [int(input()) for _ in range(B)] + [INF]

for _ in range(Q):
    x = int(input())
    i = bisect_left(s, x)
    j = bisect_left(t, x)
    best = INF
    for S in (s[i - 1], s[i]):
        for T in (t[j - 1], t[j]):
            best = min(best, min(abs(x - S), abs(x - T)) + abs(S - T))
    print(best)
