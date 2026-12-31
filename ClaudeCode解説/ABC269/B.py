rows = []
cols = []
for i in range(1, 11):
    S = input()
    for j in range(10):
        if S[j] == "#":
            rows.append(i)
            cols.append(j + 1)
print(min(rows), max(rows))
print(min(cols), max(cols))
