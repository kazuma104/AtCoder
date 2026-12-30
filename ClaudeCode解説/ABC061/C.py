import sys
input = sys.stdin.readline

N, K = map(int, input().split())
pairs = sorted(tuple(map(int, input().split())) for _ in range(N))

count = 0
for a, b in pairs:
    count += b
    if count >= K:
        print(a)
        break
