S = iter(input() + "x")
T = input().lower()
print("Yes" if all(c in S for c in T) else "No")
