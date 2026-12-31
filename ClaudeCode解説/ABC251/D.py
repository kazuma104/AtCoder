W = int(input())
weights = []
for unit in (1, 100, 10000):
    for d in range(1, 100):
        weights.append(unit * d)
weights.append(10**6)
print(len(weights))
print(*weights)
