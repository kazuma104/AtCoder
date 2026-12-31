S = [input() for _ in range(9)]
P = {(r, c) for r in range(9) for c in range(9) if S[r][c] == "#"}
count = 0
for r, c in P:
    for r2, c2 in P:
        dr, dc = r2 - r, c2 - c
        if (dr, dc) != (0, 0):
            if (r2 - dc, c2 + dr) in P and (r - dc, c + dr) in P:
                count += 1
print(count // 4)
