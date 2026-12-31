from math import pi

N = int(input())
R = sorted((int(input()) for _ in range(N)), reverse=True)
total = 0
for i, r in enumerate(R):
    if i % 2 == 0:
        total += r * r
    else:
        total -= r * r
print(total * pi)
