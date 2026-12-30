H, W = map(int, input().split())
N = int(input())
a = list(map(int, input().split()))

colors = []
for i, count in enumerate(a, start=1):
    colors += [i] * count

for row in range(H):
    line = colors[row * W:(row + 1) * W]
    if row % 2 == 1:
        line.reverse()
    print(*line)
