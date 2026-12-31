import sys
input = sys.stdin.readline

N = int(input())
intervals = sorted(tuple(map(int, input().split())) for _ in range(N))
l, r = intervals[0]
for a, b in intervals[1:]:
    if a <= r:
        r = max(r, b)
    else:
        print(l, r)
        l, r = a, b
print(l, r)
