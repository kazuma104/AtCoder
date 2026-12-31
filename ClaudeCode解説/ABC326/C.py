from bisect import bisect_left

N, M = map(int, input().split())
A = sorted(map(int, input().split()))
print(max(bisect_left(A, a + M) - i for i, a in enumerate(A)))
