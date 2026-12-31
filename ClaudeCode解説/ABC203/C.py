import sys
input = sys.stdin.readline

N, K = map(int, input().split())
friends = sorted(tuple(map(int, input().split())) for _ in range(N))
for a, b in friends:
    if a > K:
        break
    K += b
print(K)
