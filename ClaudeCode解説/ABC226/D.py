from math import gcd

N = int(input())
towns = [tuple(map(int, input().split())) for _ in range(N)]
magic = set()
for x1, y1 in towns:
    for x2, y2 in towns:
        if (x1, y1) != (x2, y2):
            dx, dy = x2 - x1, y2 - y1
            g = gcd(dx, dy)
            magic.add((dx // g, dy // g))
print(len(magic))
