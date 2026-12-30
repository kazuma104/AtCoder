from bisect import bisect_left, bisect_right

N = int(input())
A = sorted(map(int, input().split()))
B = list(map(int, input().split()))
C = sorted(map(int, input().split()))

print(sum(bisect_left(A, b) * (N - bisect_right(C, b)) for b in B))
