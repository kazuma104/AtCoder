S = input()
pos = [S.index(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
print(sum(abs(pos[i + 1] - pos[i]) for i in range(25)))
