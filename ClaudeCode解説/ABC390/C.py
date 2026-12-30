H, W = map(int, input().split())
S = [input() for _ in range(H)]
rows = [i for i in range(H) if "#" in S[i]]
left = min(S[i].index("#") for i in rows)
right = max(S[i].rindex("#") for i in rows)
ok = all("." not in S[i][left:right + 1] for i in range(rows[0], rows[-1] + 1))
print("Yes" if ok else "No")
