from bisect import bisect_left, bisect_right

N, M = map(int, input().split())
A = sorted(map(int, input().split()))
B = sorted(map(int, input().split()))
low, high = 0, 10**9 + 1
while high - low > 1:
    X = (low + high) // 2
    if bisect_right(A, X) >= M - bisect_left(B, X):
        high = X
    else:
        low = X
print(high)
