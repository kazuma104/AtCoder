from itertools import product

N, M = map(int, input().split())
cakes = [tuple(map(int, input().split())) for _ in range(N)]

best = 0
for s, t, u in product((1, -1), repeat=3):
    values = sorted((s * x + t * y + u * z for x, y, z in cakes), reverse=True)
    best = max(best, sum(values[:M]))
print(best)
