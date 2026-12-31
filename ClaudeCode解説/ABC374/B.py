S = input()
T = input()
n = max(len(S), len(T))
S = S.ljust(n)
T = T.ljust(n)
ans = 0
for i in range(n):
    if S[i] != T[i]:
        ans = i + 1
        break
print(ans)
