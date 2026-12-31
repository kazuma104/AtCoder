N = int(input())
D = [(1, 0), (0, -1), (-1, 0), (0, 1)]
x = y = d = 0
for c in input():
    if c == "S":
        x += D[d][0]
        y += D[d][1]
    else:
        d = (d + 1) % 4
print(x, y)
