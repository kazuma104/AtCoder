S = [input() for _ in range(8)]
rows = sum("#" not in r for r in S)
cols = sum("#" not in c for c in zip(*S))
print(rows * cols)
