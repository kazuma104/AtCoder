S = input()
ans = ""
for i, c in enumerate(S):
    if c == "." and (i == 0 or S[i - 1] == "#"):
        ans += "o"
    else:
        ans += c
print(ans)
