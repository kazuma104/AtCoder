S = input()
T = input()
ok = S == T
for i in range(len(S) - 1):
    if S[:i] + S[i + 1] + S[i] + S[i + 2:] == T:
        ok = True
print("Yes" if ok else "No")
