S = input()
ans = "None"
for c in "abcdefghijklmnopqrstuvwxyz":
    if c not in S:
        ans = c
        break
print(ans)
