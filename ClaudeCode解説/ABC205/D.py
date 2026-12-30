import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
skipped = [a - i for i, a in enumerate(A, 1)]  # A_i より前の、残る数の個数
for _ in range(Q):
    k = int(input())
    print(k + bisect_left(skipped, k))
