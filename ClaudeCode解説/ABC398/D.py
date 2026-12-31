N, R, C = input().split()
R, C = int(R), int(C)
S = input()
# 風と逆の向き
move = {"N": (1, 0), "S": (-1, 0), "W": (0, 1), "E": (0, -1)}
r, c = 0, 0  # たき火の場所
smoke = {(0, 0)}
out = []
for s in S:
    dr, dc = move[s]
    r += dr
    c += dc
    smoke.add((r, c))
    out.append("1" if (r + R, c + C) in smoke else "0")
print("".join(out))
