S = input()
T = input()
d = {(ord(t) - ord(s)) % 26 for s, t in zip(S, T)}
print("Yes" if len(d) == 1 else "No")
