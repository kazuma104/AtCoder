import sys

data = sys.stdin.read().split()
v = 0
play = False
out = []
for a in data[1:]:
    if a == "1":
        v += 1
    elif a == "2":
        v = max(0, v - 1)
    else:
        play = not play
    out.append("Yes" if v >= 3 and play else "No")
print("\n".join(out))
