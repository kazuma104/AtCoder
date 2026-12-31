import sys
input = sys.stdin.readline

N, M = map(int, input().split())
H = [0] + list(map(int, input().split()))
good = [True] * (N + 1)
for _ in range(M):
    a, b = map(int, input().split())
    if H[a] <= H[b]:
        good[a] = False
    if H[b] <= H[a]:
        good[b] = False
print(sum(good[1:]))
