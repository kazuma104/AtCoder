import sys
from collections import Counter
input = sys.stdin.readline

R, C, K = map(int, input().split())
N = int(input())
candies = [tuple(map(int, input().split())) for _ in range(N)]

row = [0] * (R + 1)
col = [0] * (C + 1)
for r, c in candies:
    row[r] += 1
    col[c] += 1

# number[x] = 飴が x 個ある列の本数
number = Counter(col[1:])
ans = sum(number[K - x] for x in row[1:])

# 飴のあるマスは1個多く数えているので直す
for r, c in candies:
    if row[r] + col[c] == K:
        ans -= 1
    elif row[r] + col[c] == K + 1:
        ans += 1
print(ans)
