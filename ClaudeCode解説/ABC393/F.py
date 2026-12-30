import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
queries = [[] for _ in range(N)]
for i in range(Q):
    r, x = map(int, input().split())
    queries[r - 1].append((x, i))
ans = [0] * Q
tail = []
for r in range(N):
    p = bisect_left(tail, A[r])
    if p == len(tail):
        tail.append(A[r])
    else:
        tail[p] = A[r]
    for x, i in queries[r]:
        ans[i] = bisect_right(tail, x)
print("\n".join(map(str, ans)))
