S = input()
ok = all(c.islower() if i % 2 == 0 else c.isupper() for i, c in enumerate(S))
print("Yes" if ok else "No")
