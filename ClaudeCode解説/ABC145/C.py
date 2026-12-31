from math import hypot

N = int(input())
towns = [tuple(map(int, input().split())) for _ in range(N)]
total = 0
for i in range(N):
    for j in range(i):
        x1, y1 = towns[i]
        x2, y2 = towns[j]
        total += hypot(x1 - x2, y1 - y2)
print(total * 2 / N)
