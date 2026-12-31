T = input()
U = input()
ok = False
for i in range(len(T) - len(U) + 1):
    if all(T[i + j] in ("?", U[j]) for j in range(len(U))):
        ok = True
print("Yes" if ok else "No")
