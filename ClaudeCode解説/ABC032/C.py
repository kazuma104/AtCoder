import sys
input = sys.stdin.readline

N, K = map(int, input().split())
S = [int(input()) for _ in range(N)]

if 0 in S:
    print(N)
else:
    best = 0
    left = 0
    product = 1
    for right in range(N):
        product *= S[right]
        while left <= right and product > K:
            product //= S[left]
            left += 1
        best = max(best, right - left + 1)
    print(best)
