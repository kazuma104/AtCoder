import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
A = sorted(map(int, input().split()))
for _ in range(Q):
    print(N - bisect_left(A, int(input())))
