from bisect import bisect_left

N, M = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(map(int, input().split()))
best = 10**9
for a in A:
    i = bisect_left(B, a)
    if i < M:
        best = min(best, B[i] - a)
    if i > 0:
        best = min(best, a - B[i - 1])
print(best)
