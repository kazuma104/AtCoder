import sys
input = sys.stdin.readline
from itertools import accumulate

N, M = map(int, input().split())
change = [0] * (N + 2)
for _ in range(M):
    l, r = map(int, input().split())
    change[l] += 1
    change[r + 1] -= 1
print(min(list(accumulate(change))[1:N + 1]))
