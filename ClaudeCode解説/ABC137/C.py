import sys
from collections import Counter
input = sys.stdin.readline

N = int(input())
count = Counter()
ans = 0
for _ in range(N):
    key = "".join(sorted(input().strip()))
    ans += count[key]
    count[key] += 1
print(ans)
