s = input()

ans = (-1, -1)
for i in range(len(s)):
    if i + 1 < len(s) and s[i] == s[i + 1]:
        ans = (i + 1, i + 2)
        break
    if i + 2 < len(s) and s[i] == s[i + 2]:
        ans = (i + 1, i + 3)
        break
print(*ans)
