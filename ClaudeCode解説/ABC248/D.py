import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
places = [[] for _ in range(N + 1)]
for i, a in enumerate(A, 1):
    places[a].append(i)
for _ in range(int(input())):
    l, r, x = map(int, input().split())
    print(bisect_right(places[x], r) - bisect_left(places[x], l))
