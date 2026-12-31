S = input()
T = input()
ok = all(S[i - 1] in T for i in range(1, len(S)) if S[i].isupper())
print("Yes" if ok else "No")
