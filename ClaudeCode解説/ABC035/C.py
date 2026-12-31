import sys
from itertools import accumulate
input = sys.stdin.readline

N, Q = map(int, input().split())
diff = [0] * (N + 2)
for _ in range(Q):
    l, r = map(int, input().split())
    diff[l] += 1
    diff[r + 1] -= 1

times = list(accumulate(diff))
print("".join(str(t % 2) for t in times[1:N + 1]))
