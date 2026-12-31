S = input()
ans = 0
for c in S:
    ans = ans * 26 + ord(c) - ord("A") + 1
print(ans)
