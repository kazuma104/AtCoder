import sys

input = sys.stdin.readline
N, Q = map(int, input().split())
a = [input().split() for _ in range(N)]
for _ in range(Q):
    s, t = map(int, input().split())
    print(a[s - 1][t])
