import sys
from bisect import bisect_left, bisect_right
from itertools import accumulate
input = sys.stdin.readline

N = int(input())
X = list(map(int, input().split()))
P = [0] + list(accumulate(map(int, input().split())))
for _ in range(int(input())):
    l, r = map(int, input().split())
    print(P[bisect_right(X, r)] - P[bisect_left(X, l)])
