H, W = map(int, input().split())
S = ["." * (W + 2)] + ["." + input() + "." for _ in range(H)] + ["." * (W + 2)]
ok = True
for i in range(1, H + 1):
    for j in range(1, W + 1):
        if S[i][j] == "#":
            c = [S[i - 1][j], S[i + 1][j], S[i][j - 1], S[i][j + 1]].count("#")
            if c != 2 and c != 4:
                ok = False
print("Yes" if ok else "No")
