S = input()
T = input()
j = 0
ans = []
for i, c in enumerate(T, 1):
    if j < len(S) and c == S[j]:
        ans.append(i)
        j += 1
print(*ans)
