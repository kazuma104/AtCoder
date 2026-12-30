A, B = map(int, input().split())

grid = [["."] * 100 for _ in range(50)] + [["#"] * 100 for _ in range(50)]

for k in range(B - 1):  # 白の中に黒の点を置く
    grid[k // 50 * 2][k % 50 * 2] = "#"
for k in range(A - 1):  # 黒の中に白の点を置く（下の端から）
    grid[99 - k // 50 * 2][k % 50 * 2] = "."

print(100, 100)
for row in grid:
    print("".join(row))
