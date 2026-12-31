best = 0
now = 0
for c in input():
    if c in "ACGT":
        now += 1
        best = max(best, now)
    else:
        now = 0
print(best)
