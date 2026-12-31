sx, sy, tx, ty = map(int, input().split())
x = tx - sx
y = ty - sy

path = "U" * y + "R" * x  # 行き
path += "D" * y + "L" * x  # 帰り
path += "L" + "U" * (y + 1) + "R" * (x + 1) + "D"  # 外側の行き
path += "R" + "D" * (y + 1) + "L" * (x + 1) + "U"  # 外側の帰り
print(path)
