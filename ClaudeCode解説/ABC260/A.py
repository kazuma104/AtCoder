S = input()
ans = -1
for c in S:
    if S.count(c) == 1:
        ans = c
        break
print(ans)
