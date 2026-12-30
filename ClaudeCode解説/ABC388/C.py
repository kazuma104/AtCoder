from bisect import bisect_right

N = int(input())
A = list(map(int, input().split()))
print(sum(bisect_right(A, b // 2) for b in A))
