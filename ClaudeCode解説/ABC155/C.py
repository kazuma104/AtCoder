import sys
from collections import Counter
input = sys.stdin.readline

N = int(input())
count = Counter(input().strip() for _ in range(N))
most = max(count.values())
for s in sorted(s for s, c in count.items() if c == most):
    print(s)
