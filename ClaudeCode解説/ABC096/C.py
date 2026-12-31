H, W = map(int, input().split())
s = ["." * (W + 2)]
for _ in range(H):
    s.append("." + input() + ".")
s.append("." * (W + 2))

ok = True
for i in range(1, H + 1):
    for j in range(1, W + 1):
        if s[i][j] == "#":
            if "#" not in (s[i - 1][j], s[i + 1][j], s[i][j - 1], s[i][j + 1]):
                ok = False
print("Yes" if ok else "No")
