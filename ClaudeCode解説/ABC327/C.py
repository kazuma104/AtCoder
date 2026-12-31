A = [list(map(int, input().split())) for _ in range(9)]
groups = A + list(zip(*A))
for i in range(0, 9, 3):
    for j in range(0, 9, 3):
        groups.append([A[i + a][j + b] for a in range(3) for b in range(3)])
print("Yes" if all(len(set(g)) == 9 for g in groups) else "No")
