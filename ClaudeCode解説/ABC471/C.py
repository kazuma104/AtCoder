from bisect import bisect_left

N = int(input())
A = [-(1 << 60)] + sorted(map(int, input().split())) + [1 << 60]
r = bisect_left(A, 0)
l = r - 1
x = 0
total = 0
for _ in range(N):
    if x - A[l] <= A[r] - x:
        total += x - A[l]
        x = A[l]
        l -= 1
    else:
        total += A[r] - x
        x = A[r]
        r += 1
print(total)
