S = input()
P = [i for i, c in enumerate(S, 1) if c == "#"]
for i in range(0, len(P), 2):
    print(f"{P[i]},{P[i + 1]}")
