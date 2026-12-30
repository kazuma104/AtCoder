import sys
from bisect import bisect
from collections import Counter
input = sys.stdin.readline

W, H = map(int, input().split())
N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
input()
A = list(map(int, input().split()))
input()
B = list(map(int, input().split()))
count = Counter((bisect(A, x), bisect(B, y)) for x, y in P)
pieces = (len(A) + 1) * (len(B) + 1)
print(min(count.values()) if len(count) == pieces else 0, max(count.values()))
