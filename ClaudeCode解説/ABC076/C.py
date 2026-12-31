S = input()
T = input()

candidates = []
for i in range(len(S) - len(T) + 1):
    if all(s in ("?", t) for s, t in zip(S[i:], T)):
        made = S[:i] + T + S[i + len(T):]
        candidates.append(made.replace("?", "a"))
print(min(candidates) if candidates else "UNRESTORABLE")
