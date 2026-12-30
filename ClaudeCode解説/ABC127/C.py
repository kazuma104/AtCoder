import sys
input = sys.stdin.readline

N, M = map(int, input().split())
low, high = 1, N
for _ in range(M):
    L, R = map(int, input().split())
    low = max(low, L)
    high = min(high, R)
print(max(0, high - low + 1))
