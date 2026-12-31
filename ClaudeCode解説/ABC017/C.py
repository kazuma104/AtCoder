import sys
from itertools import accumulate
input = sys.stdin.readline

N, M = map(int, input().split())
diff = [0] * (M + 2)
total = 0
for _ in range(N):
    l, r, s = map(int, input().split())
    total += s
    diff[l] += s
    diff[r + 1] -= s

lose = list(accumulate(diff))  # lose[x] = 宝石 x を避けると諦める得点
print(total - min(lose[1:M + 1]))
