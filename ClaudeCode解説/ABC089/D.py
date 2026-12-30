import sys
input = sys.stdin.readline

H, W, D = map(int, input().split())
place = [None] * (H * W + 1)
for i in range(H):
    for j, a in enumerate(map(int, input().split())):
        place[a] = (i, j)

cost = [0] * (H * W + 1)
for x in range(D + 1, H * W + 1):
    i, j = place[x - D]
    y, z = place[x]
    cost[x] = cost[x - D] + abs(i - y) + abs(j - z)

Q = int(input())
for _ in range(Q):
    L, R = map(int, input().split())
    print(cost[R] - cost[L])
