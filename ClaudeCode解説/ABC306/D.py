import sys
input = sys.stdin.readline

N = int(input())
good, bad = 0, -10**18
for _ in range(N):
    x, y = map(int, input().split())
    if x == 0:
        good = max(good, good + y, bad + y)
    else:
        bad = max(bad, good + y)
print(max(good, bad))
