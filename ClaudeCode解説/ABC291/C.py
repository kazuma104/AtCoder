N = int(input())
S = input()
move = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}
x = y = 0
seen = {(0, 0)}
for c in S:
    dx, dy = move[c]
    x += dx
    y += dy
    seen.add((x, y))
print("No" if len(seen) == N + 1 else "Yes")
