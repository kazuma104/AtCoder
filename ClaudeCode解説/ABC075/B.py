H, W = map(int, input().split())
S = ["." * (W + 2)] + ["." + input() + "." for _ in range(H)] + ["." * (W + 2)]
for i in range(1, H + 1):
    row = ""
    for j in range(1, W + 1):
        if S[i][j] == "#":
            row += "#"
        else:
            row += str(sum(S[i + dy][j - 1:j + 2].count("#") for dy in (-1, 0, 1)))
    print(row)
