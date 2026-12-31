S, T = input().split()
n = len(S)
ok = any(S[c - 1::w] == T for w in range(1, n) for c in range(1, w + 1))
print("Yes" if ok else "No")
