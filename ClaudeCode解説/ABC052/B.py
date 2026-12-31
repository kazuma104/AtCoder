N = int(input())
x = 0
best = 0
for c in input():
    if c == "I":
        x += 1
    else:
        x -= 1
    best = max(best, x)
print(best)
