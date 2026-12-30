N = input()
exact, over = 0, 1
for c in N:
    d = int(c)
    exact, over = min(exact + d, over + 10 - d), min(exact + d + 1, over + 9 - d)
print(exact)
