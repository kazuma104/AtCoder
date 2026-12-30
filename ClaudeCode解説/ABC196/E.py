import sys
input = sys.stdin.readline

N = int(input())
add = 0
low = -10**18
high = 10**18
for _ in range(N):
    a, t = map(int, input().split())
    if t == 1:
        add += a
        low += a
        high += a
    elif t == 2:
        low = max(low, a)
        high = max(high, a)
    else:
        low = min(low, a)
        high = min(high, a)
input()
for x in map(int, input().split()):
    print(min(high, max(low, x + add)))
