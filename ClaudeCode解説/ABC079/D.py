H, W = map(int, input().split())
cost = [list(map(int, input().split())) for _ in range(10)]

for k in range(10):
    for i in range(10):
        for j in range(10):
            cost[i][j] = min(cost[i][j], cost[i][k] + cost[k][j])

total = 0
for _ in range(H):
    for x in map(int, input().split()):
        if x != -1:
            total += cost[x][1]
print(total)
