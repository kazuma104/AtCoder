from itertools import permutations, product
from math import dist

N, S, T = map(int, input().split())
lines = []
for _ in range(N):
    a, b, c, d = map(int, input().split())
    lines.append(((a, b), (c, d)))
draw = sum(dist(p, q) for p, q in lines) / T
best = float("inf")
for order in permutations(lines):
    for flips in product((0, 1), repeat=N):
        now = (0, 0)
        move = 0
        for line, f in zip(order, flips):
            move += dist(now, line[f])
            now = line[1 - f]
        best = min(best, move)
print(best / S + draw)
