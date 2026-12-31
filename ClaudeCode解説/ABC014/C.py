import sys
from itertools import accumulate
input = sys.stdin.readline

n = int(input())
MAX = 10**6
diff = [0] * (MAX + 2)
for _ in range(n):
    a, b = map(int, input().split())
    diff[a] += 1
    diff[b + 1] -= 1  # b までは買うので、減るのは b+1 から

print(max(accumulate(diff)))  # 左から足した値の最大
