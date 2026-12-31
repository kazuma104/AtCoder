H, W = map(int, input().split())
a = [input() for _ in range(H)]
rows = [i for i in range(H) if "#" in a[i]]
cols = [j for j in range(W) if any(a[i][j] == "#" for i in range(H))]
for i in rows:
    print("".join(a[i][j] for j in cols))
